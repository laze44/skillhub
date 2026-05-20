<a id="gpu-hardware-profiling"></a>
# GPU Hardware Profiling

<a id="gpu-context-switch"></a>
## GPU Context Switch

Nsight Systems provides the ability to trace GPU context switches. Note that
this requires driver r435.17 or later and root permission.

To enable trace, run from the CLI using the `--gpuctxsw` option

Specifically, the behavior is as follows:

When collecting GPU context switch data as root, you will get records about
contexts from all processes. The records have valid context IDs and process IDs,
and have full-precision timestamps.

When collecting GPU context switch data as a normal user, you will still get
records about contexts from all processes. For processes running as your user,
the records have valid context ID and process IDs, and full-precision timestamps.
For processes running as a different user, the records have context ID = 0 and
process ID = 0, and reduced-precision timestamps (which are still guaranteed to
be in the correct order).

When collecting GPU context switch data in a virtual machine using vGPU, the
above rules apply to records relating to your VM. No records are collected for
contexts running on other VMs, so the timeline may show gaps when the vGPU is
switched to another VM’s context(s). We do not currently support collecting GPU
context switch data on a host system where vGPUs are in use by VMs.

<a id="gpu-metrics"></a>
## GPU Metrics

<a id="overview"></a>
### Overview

GPU Metrics feature is intended to identify performance limiters in applications
using GPU for computations and graphics. It uses periodic sampling to gather
performance metrics and detailed timing statistics associated with different GPU
hardware units taking advantage of specialized hardware to capture this data in
a single pass with minimal overhead.

**Note:** GPU Metrics will give you precise device level information, but it
does not know which process or context is involved. GPU context switch trace
provides less precise information, but will give you process and context
information.

![Example report with GPU Metrics](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/gpu-metrics-timeline.png)

These metrics provide an overview of GPU efficiency over time within compute,
graphics, and input/output (IO) activities such as:

* **IO throughputs:** PCIe, NVLink, and GPU memory bandwidth
* **SM utilization:** SMs activity, tensor core activity, instructions issued,
  warp occupancy, and unassigned warp slots

It is designed to help users answer the common questions:

* Is my GPU idle?
* Is my GPU full? Enough kernel grids size and streams? Are my SMs and warp
  slots full?
* Am I using TensorCores?
* Is my instruction rate high?
* Am I possibly blocked on IO, or number of warps, etc

Nsight Systems GPU Metrics is only available for Linux targets on x86-64 and
aarch64, and for Windows targets. It requires NVIDIA Turing architecture or
newer.

Minimum required driver versions:

* NVIDIA Turing architecture TU10x, TU11x - r440
* NVIDIA Ampere architecture GA100 - r450
* NVIDIA Ampere architecture GA100 MIG - r470 TRD1
* NVIDIA Ampere architecture GA10x - r455

Note

**Permissions:** Elevated permissions are required. On Linux use sudo to
elevate privileges. On Windows the user must run from an admin command prompt
or accept the UAC escalation dialog. See [Permissions Issues and Performance
Counters](https://developer.nvidia.com/ERR_NVGPUCTRPERM) for more information.

Note

**Tensor Core:** If you run `nsys profile --gpu-metrics-device all`, the
Tensor Core utilization can be found in the GUI under the
**SM instructions/Tensor Active** row.

Please note that it is not practical to expect a CUDA kernel to reach 100%
Tensor Core utilization since there are other overheads. In general, the more
computation-intensive an operation is, the higher Tensor Core utilization
rate the CUDA kernel can achieve.

<a id="launching-gpu-metrics-from-the-cli"></a>
### Launching GPU Metrics from the CLI

GPU Metrics feature is controlled with 3 CLI switches:

* `--gpu-metrics-device=[all, none, <index>]` selects GPUs to sample (default
  is none)
* `--gpu-metrics-set=[<alias>, file:<file name>]` selects metric set to use (default
  is the 1st suitable from the list)
* `--gpu-metrics-frequency=[10..200000]` selects sampling frequency in Hz
  (default is 10000)

To profile with default options and sample GPU Metrics on GPU 1:

```

<a id="launching-gpu-metrics-from-the-gui"></a>
# Must have elevated permissions (see https://developer.nvidia.com/ERR_NVGPUCTRPERM) or be root (Linux) or Administrator (Windows)
$ nsys profile --gpu-metrics-device=1 ./my-app
```

To list available GPUs, use:

```
$ nsys profile --gpu-metrics-device=help
Possible --gpu-metrics-device values are:
    0: Quadro GV100 PCI[0000:17:00.0] (not supported)
    1: GeForce RTX 2070 SUPER PCI[0000:65:00.0]
    all: Select all supported GPUs
    none: Disable GPU Metrics [Default]
```

By default, the first **metric set** which supports all selected GPUs is used.
But you can manually select another metric set from the list. To see available
metric sets, use:

```
$ nsys profile --gpu-metrics-set=help
Possible --gpu-metrics-set values are:
    tu10x        : General Metrics for NVIDIA TU10x (any frequency)
    tu11x        : General Metrics for NVIDIA TU11x (any frequency)
    ga100        : General Metrics for NVIDIA GA100 (any frequency)
    ga10x        : General Metrics for NVIDIA GA10x (any frequency)
    ga10b        : General Metrics for NVIDIA GA10B (any frequency)
    gh100        : General Metrics for NVIDIA GH100 (any frequency)
    ad10x        : General Metrics for NVIDIA AD10x (any frequency)
    tu10x-gfxt   : Graphics Throughput Metrics for NVIDIA TU10x (frequency >= 10kHz)
    ga10x-gfxt   : Graphics Throughput Metrics for NVIDIA GA10x (frequency >= 10kHz)
    ad10x-gfxt   : Graphics Throughput Metrics for NVIDIA AD10x (frequency >= 10kHz)
    ga10x-gfxact : Graphics Async Compute Triage Metrics for NVIDIA GA10x (frequency >= 10kHz)
    file:<file name> : use metric set from a given file
```

By default, **sampling frequency** is set to 10 kHz. But you can manually set it
from 10 Hz to 200 kHz using

```
--gpu-metrics-frequency=<value>
```

<a id="sampling-frequency"></a>
### Launching GPU Metrics from the GUI

For commands to launch GPU Metrics from the CLI with examples, see
[Profiling from the CLI](01-profiling-from-the-cli.md#cli-profiling)

When launching analysis in Nsight Systems, select **Collect GPU Metrics**.

![GPU Metrics: GUI overview](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/gpu-metrics-gui-overview.png)

Select the **GPUs** dropdown to pick which GPUs you wish to sample.

Select the **Metric set:** dropdown to choose which available metric set you
would like to sample.

![GPU Metrics: Metric sets](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/gpu-metrics-gui-metric-sets.png)

Note that metric sets for GPUs that are not being sampled will be greyed out.

<a id="available-metrics"></a>
### Sampling frequency

Sampling frequency can be selected from the range of 10 Hz - 200 kHz. The
default value is 10 kHz.

The maximum sampling frequency without buffer overflow events depends on GPU
(SM count), GPU load intensity, and overall system load. The bigger the chip and
the higher the load, the lower the maximum frequency. If you need higher
frequency, you can increase it until you get “Buffer overflow” message in the
Diagnostics Summary report page.

Each metric set has a recommended sampling frequency range in its description.
These ranges are approximate. If you observe `Inconsistent Data` or
`Missing Data` ranges on timeline, please try closer to the recommended
frequency.

<a id="exporting-and-querying-data"></a>
### Available metrics

* **GPC Clock Frequency** - `gpc__cycles_elapsed.avg.per_second`

  The average GPC clock frequency in hertz. In public documentation the GPC
  clock may be called the “Application” clock, “Graphic” clock, “Base” clock,
  or “Boost” clock.

  **Note**: The collection mechanism for GPC can result in a small fluctuation between samples.
* **SYS Clock Frequency** - `sys__cycles_elapsed.avg.per_second`

  The average SYS clock frequency in hertz. The GPU front end (command processor), copy engines, and the performance monitor run at the SYS clock. On Turing and NVIDIA GA100 GPUs the sampling frequency is based upon a period of SYS clocks (not time) so samples per second will vary with SYS clock. On NVIDIA GA10x GPUs the sampling frequency is based upon a fixed frequency clock. The maximum frequency scales linearly with the SYS clock.
* **GR Active** - `gr__cycles_active.sum.pct_of_peak_sustained_elapsed`

  The percentage of cycles the graphics/compute engine is active. The graphics/compute engine is active if there is any work in the graphics pipe or if the compute pipe is processing work.

  GA100 MIG - MIG is not yet supported. This counter will report the activity of the primary GR engine.
* **Sync Compute In Flight** - `gr__dispatch_cycles_active_queue_sync.avg.pct_of_peak_sustained_elapsed`

  The percentage of cycles with synchronous compute in flight.

  CUDA: CUDA will only report synchronous queue in the case of MPS configured with 64 sub-context. Synchronous refers to work submitted in VEID=0.

  Graphics: This will be true if any compute work submitted from the direct queue is in flight.
* **Async Compute in Flight** - `gr__dispatch_cycles_active_queue_async.avg.pct_of_peak_sustained_elapsed`

  The percentage of cycles with asynchronous compute in flight.

  CUDA: CUDA will only report all compute work as asynchronous. The one exception is if MPS is configured and all 64 sub-context are in use. 1 sub-context (VEID=0) will report as synchronous.

  Graphics: This will be true if any compute work submitted from a compute queue is in flight.
* **Draw Started** - `fe__draw_count.avg.pct_of_peak_sustained_elapsed`

  The ratio of draw calls issued to the graphics pipe to the maximum sustained rate of the graphics pipe.

  **Note:**The percentage will always be very low as the front end can issue draw calls significantly faster than the pipe can execute the draw call. The rendering of this row will be changed to help indicate when draw calls are being issued.
* **Dispatch Started** - `gr__dispatch_count.avg.pct_of_peak_sustained_elapsed`

  The ratio of compute grid launches (dispatches) to the compute pipe to the maximum sustained rate of the compute pipe.

  **Note:** The percentage will always be very low as the front end can issue grid launches significantly faster than the pipe can execute the draw call. The rendering of this row will be changed to help indicate when grid launches are being issued.
* **Vertex/Tess/Geometry Warps in Flight** - `tpc__warps_active_shader_vtg_realtime.avg.pct_of_peak_sustained_elapsed`

  The ratio of active vertex, geometry, tessellation, and meshlet shader warps resident on the SMs to the maximum number of warps per SM as a percentage.
* **Pixel Warps in Flight** - `tpc__warps_active_shader_ps_realtime.avg.pct_of_peak_sustained_elapsed`

  The ratio of active pixel/fragment shader warps resident on the SMs to the maximum number of warps per SM as a percentage.
* **Compute Warps in Flight** - `tpc__warps_active_shader_cs_realtime.avg.pct_of_peak_sustained_elapsed`

  The ratio of active compute shader warps resident on the SMs to the maximum number of warps per SM as a percentage.
* **Active SM Unused Warp Slots** - `tpc__warps_inactive_sm_active_realtime.avg.pct_of_peak_sustained_elapsed`

  The ratio of inactive warp slots on the SMs to the maximum number of warps per SM as a percentage. This is an indication of how many more warps may fit on the SMs if occupancy is not limited by a resource such as max warps of a shader type, shared memory, registers per thread, or thread blocks per SM.
* **Idle SM Unused Warp Slots** - `tpc__warps_inactive_sm_idle_realtime.avg.pct_of_peak_sustained_elapsed`

  The ratio of inactive warps slots due to idle SMs to the the maximum number of warps per SM as a percentage.

This is an indicator that the current workload on the SM is not sufficient to put work on all SMs. This can be due to:

* CPU starving the GPU
* current work is too small to saturate the GPU
* current work is trailing off but blocking next work
* **SMs Active** - `sm__cycles_active.avg.pct_of_peak_sustained_elapsed`

  The ratio of cycles SMs had at least 1 warp in flight (allocated on SM) to the number of cycles as a percentage. A value of 0 indicates all SMs were idle (no warps in flight). A value of 50% can indicate some gradient between all SMs active 50% of the sample period or 50% of SMs active 100% of the sample period.
* **SM Issue** - `sm__inst_executed_realtime.avg.pct_of_peak_sustained_elapsed`

  The ratio of cycles that SM sub-partitions (warp schedulers) issued an instruction to the number of cycles in the sample period as a percentage.
* **Tensor Active** - `sm__pipe_tensor_cycles_active_realtime.avg.pct_of_peak_sustained_elapsed`

  The ratio of cycles the SM tensor pipes were active issuing tensor instructions to the number of cycles in the sample period as a percentage.

  TU102/4/6: This metric is not available on TU10x for periodic sampling. Please see Tensor Active/FP16 Active.
* **Tensor Active / FP16 Active** - `sm__pipe_shared_cycles_active_realtime.avg.pct_of_peak_sustained_elapsed`

  TU102/4/6 only

  The ratio of cycles the SM tensor pipes or FP16x2 pipes were active issuing tensor instructions to the number of cycles in the sample period as a percentage.
* **DRAM Read Bandwidth** - `dramc__read_throughput.avg.pct_of_peak_sustained_elapsed`, `dram__read_throughput.avg.pct_of_peak_sustained_elapsed`
* **VRAM Read Bandwidth** - `FBPA.TriageA.dramc__read_throughput.avg.pct_of_peak_sustained_elapsed`, `FBSP.TriageSCG.dramc__read_throughput.avg.pct_of_peak_sustained_elapsed`, `FBSP.TriageAC.dramc__read_throughput.avg.pct_of_peak_sustained_elapsed`

  The ratio of cycles the DRAM interface was active reading data to the elapsed cycles in the same period as a percentage.
* **DRAM Write Bandwidth** - `dramc__write_throughput.avg.pct_of_peak_sustained_elapsed`, `dram__write_throughput.avg.pct_of_peak_sustained_elapsed`
* **VRAM Write Bandwidth** - `FBPA.TriageA.dramc__write_throughput.avg.pct_of_peak_sustained_elapsed`, `FBSP.TriageSCG.dramc__write_throughput.avg.pct_of_peak_sustained_elapsed`, `FBSP.TriageAC.dramc__write_throughput.avg.pct_of_peak_sustained_elapsed`

  The ratio of cycles the DRAM interface was active writing data to the elapsed cycles in the same period as a percentage.
* **NVLink bytes received** - `nvlrx__bytes.avg.pct_of_peak_sustained_elapsed`

  The ratio of bytes received on the NVLink interface to the maximum number of bytes receivable in the sample period as a percentage. This value includes protocol overhead.
* **NVLink bytes transmitted** - `nvltx__bytes.avg.pct_of_peak_sustained_elapsed`

  The ratio of bytes transmitted on the NVLink interface to the maximum number of bytes transmittable in the sample period as a percentage. This value includes protocol overhead.
* **PCIe Read Throughput** - `pcie__read_bytes.avg.pct_of_peak_sustained_elapsed`

  The ratio of bytes received on the PCIe interface to the maximum number of bytes receivable in the sample period as a percentage. The theoretical value is calculated based upon the PCIe generation and number of lanes. This value includes protocol overhead.
* **PCIe Write Throughput** - `pcie__write_bytes.avg.pct_of_peak_sustained_elapsed`

  The ratio of bytes transmitted on the PCIe interface to the maximum number of bytes receivable in the sample period as a percentage. The theoretical value is calculated based upon the PCIe generation and number of lanes. This value includes protocol overhead.
* **PCIe Read Requests to BAR1** - `pcie__rx_requests_aperture_bar1_op_read.sum`
* **PCIe Write Requests to BAR1** - `pcie__rx_requests_aperture_bar1_op_write.sum`

  BAR1 is a PCI Express (PCIe) interface used to allow the CPU or other devices to directly access GPU memory. The GPU normally transfers memory with its copy engines, which would not show up as BAR1 activity. The GPU drivers on the CPU do a small amount of BAR1 accesses, but heavier traffic is typically coming from other technologies.

  On Linux, technologies like GPU Direct, GPU Direct RDMA, and GPU Direct Storage transfer data across PCIe BAR1. In the case of GPU Direct RDMA, that would be an Ethernet or InfiniBand adapter directly writing to GPU memory.

  On Windows, Direct3D12 resources can also be made accessible directly to the CPU via NVAPI functions to support small writes or reads from GPU buffers, in this case too many BAR1 accesses can indicate a performance issue, like it has been demonstrated in the Optimizing DX12 Resource Uploads to the GPU Using CPU-Visible VRAM technical blog post.

<a id="id8"></a>
### Exporting and Querying Data

It is possible to access metric values for automated processing using the
Nsight Systems CLI export capabilities.

An example that extracts values of “SMs Active”:

```
$ nsys export -t sqlite report.nsys-rep
$ sqlite3 report.sqlite "SELECT rawTimestamp, CAST(JSON_EXTRACT(data, '$.\"SMs Active\"') as INTEGER) as value FROM GENERIC_EVENTS WHERE value != 0 LIMIT 10"

309277039|80
309301295|99
309325583|99
309349776|99
309373872|60
309397872|19
309421840|100
309446000|100
309470096|100
309494161|99
```

An overview of data stored in each event (JSON):

```
$ sqlite3 report.sqlite "SELECT data FROM GENERIC_EVENTS LIMIT 1"
{
"Unallocated Warps in Active SM": "0",
"Compute Warps In Flight": "52",
"Pixel Warps In Flight": "0",
"Vertex\/Tess\/Geometry Warps In Flight": "0",
"Total SM Occupancy": "52",
"GR Active (GE\/CE)": "100",
"Sync Compute In Flight": "0",
"Async Compute In Flight": "98",
"NVLink bytes received": "0",
"NVLink bytes transmitted": "0",
"PCIe Rx Throughput": "0",
"PCIe Tx Throughput": "1",
"DRAM Read Throughput": "0",
"DRAM Write Throughput": "0",
"Tensor Active \/ FP16 Active": "0",
"SM Issue": "10",
"SMs Active": "52"
}
```

Values are integer percentages (0..100)

### Limitations

* If metric sets with NVLink are used but the links are not active, they may
  appear as fully utilized.
* Only one tool that subscribes to these counters can be used at a time,
  therefore, Nsight Systems GPU Metrics feature cannot be used at the same time
  as the following tools:

  + Nsight Graphics
  + Nsight Compute
  + DCGM (Data Center GPU Manager)

    Use the following command:

    - `dcgmi profile --pause`
    - `dcgmi profile --resume`

    Or API:

    - `dcgmProfPause`
    - `dcgmProfResume`
  + Non-NVIDIA products which use:

    - CUPTI sampling used directly in the application. CUPTI trace is okay
      (although it will block Nsight Systems CUDA trace)
    - DCGM library
* Nsight Systems limits the amount of memory that can be used to store GPU
  Metrics samples. Analysis with higher sampling rates or on GPUs with more
  SMs has a risk of exceeding this limit. This will lead to gaps on timeline
  filled with `Missing Data` ranges. Future releases will reduce the
  frequency of this happening.
