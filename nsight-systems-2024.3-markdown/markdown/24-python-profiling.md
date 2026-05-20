<a id="python-profiling"></a>
# Python Profiling

<a id="python-backtrace-sampling"></a>
## Python Backtrace Sampling

Nsight Systems for Arm server (SBSA) platforms, x86 Linux and Windows targets, is capable of periodically capturing Python backtrace information. This functionality is available when tracing Python interpreters of version 3.9 or later. Capturing python backtrace is done in periodic samples, in a selected frequency ranging from 1Hz - 2KHz with a default value of 1KHz. Note that this feature provides meaningful backtraces for Python processes, when profiling Python-only workflows, consider disabling the CPU sampling option to reduce overhead.

To enable Python backtrace sampling from Nsight Systems:

**CLI** — Set `--python-sampling=true` and use the `--python-sampling-frequency` option to set the sampling rate.

**GUI** — Select the **Collect Python backtrace samples** checkbox.

> ![Configure Python Backtrace](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/configure-python-backtrace-sampling.png)

Example screenshot:

![Python Backtrace sampling](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/python-backtrace-sampling.png)

<a id="python-functions-trace"></a>
## Python Functions Trace

Nsight Systems for Arm server (SBSA) platforms, x86 Linux and Windows targets, is capable of using NVTX to annotate Python functions.

The Python source code does not require any changes. This feature requires CPython interpreter, release 3.8 or later.

The annotations are configured in a JSON file. An example file is located in Nsight Systems installation folder in `<target-platform-folder>/PythonFunctionsTrace/annotations.json`.

**Notes:**

* Annotating function from module `__main__` is not supported.

To enable Python functions trace from Nsight Systems:

**CLI** — Set `--python-functions-trace=<json_file>`.

**GUI** — Select the **Python Functions trace** checkbox and specify the JSON file.

> ![Configure Python Functions Trace](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/configure-python-functions-trace.png)

Example screenshot:

![Python Functions Trace](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/python-functions-trace.png)

<a id="python-gil-tracing"></a>
## Python GIL Tracing

Nsight Systems for Arm server (SBSA) platforms, x86 Linux and Windows targets, is capable of tracing when Python threads are waiting to hold and holding the GIL (Global Interpreter Lock).

The Python source code does not require any changes. This feature requires CPython interpreter, release 3.9 or later.

**CLI** — Set `--trace=python-gil`.

**GUI** — Select the **Trace GIL** checkbox under **Python profiling options**.

> ![Configure Python GIL Tracing](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/configure-python-gil-tracing.png)

Example screenshot:

![Python GIL Tracing](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/python-gil-tracing.png)
