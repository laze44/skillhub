<a id="stutter-analysis"></a>
# Stutter Analysis

<a id="stutter-analysis-overview"></a>

Stutter Analysis Overview

Nsight Systems on Windows targets displays stutter analysis visualization aids for profiled graphics applications that use either OpenGL, D3D11, D3D12 or Vulkan, as detailed below in the following sections.

<a id="fps-overview"></a>
## FPS Overview

The Frame Duration section displays frame durations on both the CPU and the GPU.

> ![FPS overview](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/fps_overview.png)

The frame duration row displays live FPS statistics for the current timeline viewport. Values shown are:

1. Number of CPU frames shown of the total number captured
2. Average, minimal, and maximal CPU frame time of the currently displayed time range
3. Average FPS value for the currently displayed frames
4. The 99th percentile value of the frame lengths (such that only 1% of the frames in the range are longer than this value).

The values will update automatically when scrolling, zooming or filtering the timeline view.

> ![FPS stutter row](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/stutter_row.png)

The stutter row highlights frames that are significantly longer than the other frames in their immediate vicinity.

The stutter row uses an algorithm that compares the duration of each frame to the median duration of the surrounding 19 frames. Duration difference under 4 milliseconds is never considered a stutter, to avoid cluttering the display with frames whose absolute stutter is small and not noticeable to the user.

For example, if the stutter threshold is set at 20%:

1. Median duration is 10 ms. Frame with 13 ms time will not be reported (relative difference > 20%, absolute difference < 4 ms)
2. Median duration is 60 ms. Frame with 71 ms time will not be reported (relative difference < 20%, absolute difference > 4 ms)
3. Median duration is 60 ms. Frame with 80 ms is a stutter (relative difference > 20%, absolute difference > 4 ms, both conditions met)

**OSC detection**

The “19 frame window median” algorithm by itself may not work well with some cases of “oscillation” (consecutive fast and slow frames), resulting in some false positives. The median duration is not meaningful in cases of oscillation and can be misleading.

To address the issue and identify if oscillating frames, the following method is applied:

1. For every frame, calculate the median duration, 1st and 3rd quartiles of 19-frames window.
2. Calculate the delta and ratio between 1st and 3rd quartiles.
3. If the 90th percentile of 3rd - 1st quartile delta array > 4 ms AND the 90th percentile of 3rd/1st quartile array > 1.2 (120%) then mark the results with “OSC” text.

Right-clicking the Frame Duration row caption lets you choose the target frame rate (30, 60, 90 or custom frames per second).

![FPS pick](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/fps_pick.png)

By clicking the Customize FPS Display option, a customization dialog pops up. In the dialog, you can now define the frame duration threshold to customize the view of the potentially problematic frames. In addition, you can define the threshold for the stutter analysis frames.

![fps_customizations](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/fps_customizations.png)

Frame duration bars are color coded:

* Green, the frame duration is shorter than required by the target FPS ratio.
* Yellow, duration is slightly longer than required by the target FPS rate.
* Red, duration far exceeds that required to maintain the target FPS rate.

![Bad FPS](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/bad_fps.png)

The CPU Frame Duration row displays the CPU frame duration measured between the ends of consecutive frame boundary calls:

* The OpenGL frame boundaries are `eglSwapBuffers/glXSwapBuffers/SwapBuffers` calls.
* The D3D11 and D3D12 frame boundaries are `IDXGISwapChainX::Present` calls.
* The Vulkan frame boundaries are `vkQueuePresentKHR` calls.

The timing of the actual calls to the frame boundary calls can be seen in the blue bar at the bottom of the CPU frame duration row

The GPU Frame Duration row displays the time measured between

* The start time of the first GPU workload execution of this frame.
* The start time of the first GPU workload execution of the next frame.

**Reflex SDK**

NVIDIA Reflex SDK is a series of NVAPI calls that allow applications to integrate the Ultra Low Latency driver feature more directly into their game to further optimize synchronization between simulation and rendering stages and lower the latency between user input and final image rendering. For more details about Reflex SDK, see [Reflex SDK Site](https://developer.nvidia.com/reflex/).

Nsight Systems will automatically capture NVAPI functions when either Direct3D 11, Direct3D 12, or Vulkan API trace are enabled.

The Reflex SDK row displays timeline ranges for the following types of latency markers:

* RenderSubmit.
* Simulation.
* Present.
* Driver.
* OS Render Queue.
* GPU Render.

![Reflex SDK](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/reflex_sdk.png)

**Performance Warnings row**

This row shows performance warnings and common pitfalls that are automatically detected based on the enabled capture types. Warnings are reported for:

* ETW performance warnings
* Vulkan calls to `vkQueueSubmit` and D3D12 calls to `ID3D12CommandQueue::ExecuteCommandList` that take a longer time to execute than the total time of the GPU workloads they generated
* [D3D12 Memory Operation warnings](https://archive.docs.nvidia.com/nsight-systems/2024.3/UserGuide/topics/d3d12-trace)
* Usage of Vulkan API functions that may adversely affect performance
* Creation of a Vulkan device with memory zeroing, whether by physical device default or manually
* Vulkan command buffer barrier which can be combined or removed, such as subsequent barriers or read-to-read barriers

![Performance Warnings row](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/fps_performance_warnings.png)

<a id="frame-health"></a>
## Frame Health

The Frame Health row displays actions that took significantly a longer time during the current frame, compared to the median time of the same actions executed during the surrounding 19-frames. This is a great tool for detecting the reason for frame time stuttering. Such actions may be: shader compilation, present, memory mapping, and more. Nsight Systems measures the accumulated time of such actions in each frame. For example: calculating the accumulated time of shader compilations in each frame and comparing it to the accumulated time of shader compilations in the surrounding 19 frames.

Example of a Vulkan frame health row:

![Frame Health Vulkan](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/vulkan_frame_health.png)
![Frame Health DX12](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/dx12_frame_health.png)

<a id="id3"></a>

<a id="windows-gpu-memory-utilization"></a>
## Windows GPU Memory Utilization

Each GPU has two rows detailing its memory utilization: **GPU VRAM**, showing
the memory consumed on the device, and **GPU WDDM SYSMEM**, showing the memory
consumed on the host computer RAM.

![Memory Utilization rows](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/memory_utilization.png)

These rows show a green-colored line graph for the memory budget for this memory
segment, and an orange-colored line graph for the actual amount of memory used.
Note that these graphs are scaled to fit the highest value enconutered, as
indicated by the “Y axis” value in the row header. You can use the vertical zoom
slider in the top-right of the timeline view to make the row taller and view the
graph in more detail.

![Vertical Zoom slider](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/vertical-scroll.png)

Note that the value in the GPU VRAM row is not the same as the CUDA kernel
memory allocation graph, see [CUDA GPU Memory Allocation Graph](14-cuda-trace.md#cuda-gpu-memory-allocation-graph) for that
functionality.

The GPU VRAM row also has several child rows, accessed by expanding the row in
the tree view

![GPU VRAM row expanded](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/memory_utilization_gpu_vram.png)

**VidMm Device Suspension**

This row displays time ranges when the GPU memory manager suspended all memory
transfer operations, pending the completion of a single memory transfer.

**Demoted Memory**

This row displays the amount of VRAM that was demoted from GPU local memory to
non-local memory (possibly due to exceeding the VRAM budget) as a blue-colored
line graph. High amounts of demoted memory could be indicative of video memory
leaks or poor memory management. Note that the Demoted memory row is scaled to
its highest value, similar to the GPU VRAM and GPU WDDM SYSMEM rows.

**Resource Allocations**

![Resource Allocations row](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/memory_utilization_resource_allocations.png)

This row shows markers indicating resource allocation events. VRAM resources are
shown as green markers while SYSMEM resources are shown in gray. Hovering over a
marker or selecting it in the [Events view](https://archive.docs.nvidia.com/nsight-systems/2024.3/UserGuide/topics/events-view) will display
all the allocation parameters as well as the call stack that led to the
allocation event.

**Resource Migrations**

![Resource Migrations row](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/memory_utilization_resource_migrations.png)

This row displays a breakdown of resources’ movement between VRAM and SYSMEM,
focusing on resource evictions. The main row shows a timeline of total evicted
resource memory and count as a red-colored line graph.

Each child row displays a timeline of the status of each resource, as reflected
by WDDM events related to it. If the object has been named using PIX or
`ID3D11Object::SetName` / `ID3D12Object::SetName`, the name will be shown
in the row title. Whether named or not, the row title will also show the
resource dimensions, format, priority, and the memory size migrated. If the
resource was migrated in parts using subresources, the row can be expanded to
show the status for each subresource at any given time.

Expanding the row for a resource will show the individual WDDM events relevant
to it and the call stacks that led to each event.

By default, the resources are sorted by Relevance (most / largest migrations).
Right-clicking the main Resource Migrations row header allows choosing between
the following sorting options:

* Relevance
* Name
* Format
* Priority
* Earliest allocation timestamp (order of appearance on the host)
* Earliest migration timestamp (order of appearance on the device)

The top 5 resources are shown initially. If more than 5 resources exist, a row
showing the number of hidden resources and buttons allowing to show more or
fewer of them will appear below them. Right-click this row and select “show all”
or “show all collapsed” to display all the resources at once.

**Memory Transfer**

![Memory Transfer row](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/memory_utilization_memory_transfer.png)

This row shows an overview of all memory transfer operations. Device-to-host
transfers are shown in orange, host-to-device transfers are shown in green,
discarded device memory is shown in light green, and unknown events are shown
in dark gray. The height of each event marker corresponds to the amount of
memory that the event affected. Hovering over the marker will show the exact amount.

Expanding the row will show a breakdown of the events by each specific type.

<a id="vertical-synchronization"></a>
## Vertical Synchronization

The VSYNC rows display when the monitor’s vertical synchronizations occur.

![Vertical Synchronization](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/vsync.png)
