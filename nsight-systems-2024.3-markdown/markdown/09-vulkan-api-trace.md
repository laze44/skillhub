<a id="vulkan-api-trace"></a>
# Vulkan API Trace

<a id="vulkan-overview"></a>
## Vulkan Overview

Vulkan is a low-overhead, cross-platform 3D graphics and compute API, targeting a wide variety of devices from PCs to mobile phones and embedded platforms. The Vulkan API is defined by the Khronos Group. Information about Vulkan and the Khronos Group can be found at the [Khronos Vulkan Site](https://www.khronos.org/vulkan/).

Nsight Systems can capture information about Vulkan usage by the profiled process. This includes capturing the execution time of Vulkan API functions, corresponding GPU workloads, debug util labels, and frame durations. Vulkan profiling is supported on both Windows and x86 Linux operating systems.

![Vulkan overview picture](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/vulkan_overview.png)

The Command Buffer Creation row displays time periods when command buffers were being created. This enables developers to improve their application’s multi-threaded command buffer creation. Command buffer creation time period is measured between the call to `vkBeginCommandBuffer` and the call to `vkEndCommandBuffer`.

![Vulkan command buffer creation](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/vulkan_command_buffer_creation.png)

A Queue row is displayed for each Vulkan queue created by the profiled application. The API sub-row displays time periods where `vkQueueSubmit` was called. The GPU Workload sub-row displays time periods where workloads were executed by the GPU.

![Vulkan API and Workload](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/vulkan_api_and_related_workload.png)

In addition, you can see [Vulkan debug util labels](https://github.com/KhronosGroup/Vulkan-Docs/blob/master/appendices/VK_EXT_debug_utils.txt) on both the CPU and the GPU.

![Vulkan CPU marker](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/vulkan_cpu_marker.png)

Clicking on a GPU workload highlights the corresponding `vkQueueSubmit` call, and vice versa.

![Vulkan correlation](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/vulkan_correlation.png)

The Vulkan Memory Operations row contains an aggregation of all the Vulkan host-side memory operations, such as host-blocking writes and reads or non-persistent map-unmap ranges.

The row is separated into sub-rows by heap index and memory type - the tooltip for each row and the ranges inside show the heap flags and the memory property flags.

![Vulkan Memory Operations](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/vulkan_memory_operations.png)
![Vulkan Memory Operations](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/vulkan_memory_operations_row.png)

<a id="pipeline-creation-feedback"></a>
## Pipeline Creation Feedback

When tracing target application calls to Vulkan pipeline creation APIs, Nsight Systems leverages the Pipeline Creation Feedback extension to collect more details about the duration of individual pipeline creation stages.

See [Pipeline Creation Feedback extension](https://www.khronos.org/registry/vulkan/specs/1.1-extensions/html/vkspec.html#VkPipelineCreationFeedbackEXT) for details about this extension.

Vulkan pipeline creation feedback is available on NVIDIA driver release 435 or later.

![Vulkan pipeline creation feedback](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/vulkan-pipeline-creation-feedback.png)

<a id="vulkan-gpu-trace-notes"></a>
## Vulkan GPU Trace Notes

* Vulkan GPU trace is available only when tracing apps that use NVIDIA GPUs.
* The endings of Vulkan Command Buffers execution ranges on Compute and Transfer queues may appear earlier on the timeline than their actual occurrence.
