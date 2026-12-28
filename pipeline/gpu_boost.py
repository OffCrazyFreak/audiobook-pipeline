"""Keep an NVIDIA card at full clocks while Vulkan compute runs on it.

The driver leaves Vulkan-only compute in a low power state (P5, a third of the speed), but boosts for CUDA.
Uses the driver's libcuda directly, so it needs no Python packages.
"""
import contextlib
import ctypes
import threading

TICK_S, BUFFER_BYTES = 0.02, 1 << 20


def _trickle(stop):
    try:
        cuda = ctypes.CDLL("libcuda.so.1")
    except OSError:
        return  # no NVIDIA driver, so there is nothing to boost

    def call(name, *args):
        code = getattr(cuda, name)(*args)
        if code:
            raise RuntimeError(f"{name} returned CUDA error {code}")

    device, context, buffer = ctypes.c_int(), ctypes.c_void_p(), ctypes.c_uint64()
    try:
        call("cuInit", 0)
        call("cuDeviceGet", ctypes.byref(device), 0)
        call("cuCtxCreate_v2", ctypes.byref(context), 0, device)
        try:
            call("cuMemAlloc_v2", ctypes.byref(buffer), ctypes.c_size_t(BUFFER_BYTES))
            # A trickle of real work, because an idle context is not proven to hold the clocks up.
            while not stop.wait(TICK_S):
                call("cuMemsetD32_v2", buffer, 0, ctypes.c_size_t(BUFFER_BYTES // 4))
                call("cuCtxSynchronize")
        finally:
            call("cuCtxDestroy_v2", context)
    except RuntimeError as e:
        print(f"Error: GPU boost unavailable, checking may run slower: {e}", flush=True)


@contextlib.contextmanager
def full_speed():
    """Hold full clocks for the duration of the block."""
    stop = threading.Event()
    thread = threading.Thread(target=_trickle, args=(stop,), daemon=True)
    thread.start()
    try:
        yield
    finally:
        stop.set()
        thread.join(timeout=5)  # a wedged driver must not stall the check
