<a id="nvtx-trace"></a>
# NVTX Trace

The NVIDIA Tools Extension Library (NVTX) is a powerful mechanism that allows
users to manually instrument their application. Nsight Systems can then collect
the information and present it on the timeline.

Nsight Systems supports version 3.0 of the NVTX specification.

The following features are supported:

* Domains

  ```
  nvtxDomainCreate(), nvtxDomainDestroy()
  ```

  ```
  nvtxDomainRegisterString()
  ```
* Push-pop ranges (nested ranges that start and end in the same thread).

  ```
  nvtxRangePush(), nvtxRangePushEx()
  ```

  ```
  nvtxRangePop()
  ```

  ```
  nvtxDomainRangePushEx()
  ```

  ```
  nvtxDomainRangePop()
  ```
* Start-end ranges (ranges that are global to the process and are not restricted
  to a single thread)

  ```
  nvtxRangeStart(), nvtxRangeStartEx()
  ```

  ```
  nvtxRangeEnd()
  ```

  ```
  nvtxDomainRangeStartEx()
  ```

  ```
  nvtxDomainRangeEnd()
  ```
* Marks

  ```
  nvtxMark(), nvtxMarkEx()
  ```

  ```
  nvtxDomainMarkEx()
  ```
* Thread names

  ```
  nvtxNameOsThread()
  ```
* Categories

  ```
  nvtxNameCategory()
  ```

  ```
  nvtxDomainNameCategory()
  ```

To learn more about specific features of NVTX, please refer to the NVTX header
file: `nvToolsExt.h` or the [NVTX documentation](https://nvidia.github.io/NVTX/).

To use NVTX in your application, follow these steps:

1. Add `#include "nvtx3/nvToolsExt.h"` in your source code. The nvtx3
   directory is located in the Nsight Systems package in the
   Target-<architecture>/nvtx/include directory and is available via github at
   <http://github.com/NVIDIA/NVTX>.
2. Add the following compiler flag: `-ldl`
3. Add calls to the NVTX API functions. For example, try adding
   `nvtxRangePush("main")` in the beginning of the `main()` function, and
   `nvtxRangePop()` just before the return statement in the end.

   For convenience in C++ code, consider adding a wrapper that implements RAII
   (resource acquisition is initialization) pattern, which would guarantee that
   every range gets closed.
4. In the project settings, select the **Collect NVTX trace** checkbox.

In addition, by enabling the “Insert NVTX Marker hotkey” option it is possible
to add NVTX markers to a running non-console applications by pressing the
F11 key. These will appear in the report under the NVTX Domain named “HotKey
markers”.

Typically calls to NVTX functions can be left in the source code even if the
application is not being built for profiling purposes, since the overhead is
very low when the profiler is not attached.

NVTX is not intended to annotate very small pieces of code that are being called
very frequently. A good rule of thumb to use: if code being annotated usually
takes less than 1 microsecond to execute, adding an NVTX range around this code
should be done carefully.

Note

Range annotations should be matched carefully. If many ranges are opened but
not closed, Nsight Systems has no meaningful way to visualize it. A rule of
thumb is to not have more than a couple dozen ranges open at any point in
time. Nsight Systems does not support reports with many unclosed ranges.

**NVTX Payloads and Counters (Preview)**

NVTX Extended Payloads and NVTX Counters increase the flexibility of NVTX
annotations by allowing users to pass arbitrary structured data
to NVTX events. This then will allow users to define the layout of this data in
the Nsight Systems UI without additional data conversion.

For more information, see [NVTX documentation](https://nvidia.github.io/NVTX/).

> ![NVTX Payloads and Counters](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/nvtx-payloads.png)

**NVTX Domains and Categories**

NVTX domains enable scoping of annotations. Unless specified differently, all
events and annotations are in the default domain. Additionally, categories can
be used to group events.

Nsight Systems gives the user the ability to include or exclude NVTX events from
a particular domain. This can be especially useful if you are profiling across
multiple libraries and are only interested in nvtx events from some of them.

![NVTX domain selection screen](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/nvtx-domain.png)

This functionality is also available from the CLI. See the CLI documentation
for `--nvtx-domain-include` and `--nvtx-domain-exclude` for more details.

Categories that are set in by the user will be recognized and displayed in the
GUI.

![NVTX screenshot with domains and categories](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/nvtx-screenshot.png)
