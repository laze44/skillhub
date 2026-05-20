<a id="nvidia-video-profiling"></a>
# NVIDIA Video Profiling

<a id="nvidia-video-hardware-profiling"></a>
## NVIDIA Video Hardware Profiling

<a id="limitations-requirements"></a>
### Limitations/Requirements

NVIDIA Video Hardware profiling requires:

* Linux (x86\_64 or Arm) and Windows (x86\_64)
* Only covers desktop platforms running ResMan kernel driver
* Driver version >= 535
* GPU architecture Turing+

No NVIDIA Video Hardware profiling for:

* Mobile platforms
* Driver version < 535
* GPU architecture < Turing
* GSP is enabled and Driver < 545.31
* MIG is enabled
* Confidential computing is enabled
* vGPU

To learn more about GSP and on which GPUs it’s enabled by default, see the
following [link](https://download.nvidia.com/XFree86/Linux-x86_64/510.39.01/README/gsp.html).

To turn off GSP permanently:

```
sudo su -c 'echo options nvidia NVreg_EnableGpuFirmware=0 > /etc/modprobe.d/nvidia-gsp.conf'
sudo update-initramfs -u # for Ubuntu-based systems
```

Then reboot.

Alternatively if you do not wish to reboot, this will disable
until the next reboot:

```
sudo rmmod nvidia_uvm nvidia_drm nvidia_modeset nvidia && \
sudo insmod /lib/modules/$(uname -r)/updates/dkms/nvidia.ko NVreg_EnableGpuFirmware=0
for i in $(seq 0 7); do sudo nvidia-smi -i $i -pm ENABLED; done
```

<a id="running-from-the-cli"></a>
### Running from the CLI

The feature is enabled through the `--gpu-video-device` option. It is available
from the `nsys profile`, `nsys launch` and `nsys start` commands.

The option behaves exactly like `--gpu-metrics-device` and accepts the
following arguments:

* `--gpu-video-device help` - List supported devices and their IDs, List
  unsupported devices (if any) and the reason.
* `--gpu-video-device none` - Turn the feature off.
* `--gpu-video-device all` - Turn the feature on on all supported devices. An
  error is returned if no devices support the feature.
* `--gpu-video-device <id1,id2,...>` - Turn the feature on the specified
  devices. The ID corresponds to what `help` returns. An error is returned if
  the ID is invalid.

Example:

```
$ nsys profile --gpu-video-device help
Possible --gpu-video-device values are:
    0: NVIDIA GeForce RTX 3070 PCI[0000:65:00.0]
    all: Select all supported GPUs
    none: Disable GPU video accelerator tracing [Default]

Some GPUs don't support video accelerator tracing:
    Quadro P620 PCI[0000:04:00.0] (reason = Arch Pascal < Turing)

See the user guide: https://docs.nvidia.com/nsight-systems/UserGuide/index.html
```

Note that this is a system-wide feature; i.e., it doesn’t require a program to
be launched.

![video hardware trace example](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/video-hardware.png)

<a id="nvidia-video-codec-sdk-trace"></a>
## NVIDIA Video Codec SDK Trace

Nsight Systems for x86 Linux and Windows targets can trace calls from the NV Video Codec SDK. This software trace can be launched from the GUI or using the `--trace nvvideo` from the CLI

![NV Video Codec SDK trace selection](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/select-video-codec.png)

On the timeline, calls on the CPU to the NV Encoder API and NV Decoder API will be shown.

![NV Video Codec SDK trace in timeline](https://archive.docs.nvidia.com/nsight-systems/2024.3/_images/video-codec-trace.png)

<a id="nv-encoder-api-functions-traced-by-default"></a>
### NV Encoder API Functions Traced by Default

```
NvEncodeAPICreateInstance
nvEncOpenEncodeSession
nvEncGetEncodeGUIDCount
nvEncGetEncodeGUIDs
nvEncGetEncodeProfileGUIDCount
nvEncGetEncodeProfileGUIDs
nvEncGetInputFormatCount
nvEncGetInputFormats
nvEncGetEncodeCaps
nvEncGetEncodePresetCount
nvEncGetEncodePresetGUIDs
nvEncGetEncodePresetConfig
nvEncGetEncodePresetConfigEx
nvEncInitializeEncoder
nvEncCreateInputBuffer
nvEncDestroyInputBuffer
nvEncCreateBitstreamBuffer
nvEncDestroyBitstreamBuffer
nvEncEncodePicture
nvEncLockBitstream
nvEncUnlockBitstream
nvEncLockInputBuffer
nvEncUnlockInputBuffer
nvEncGetEncodeStats
nvEndGetSequenceParams
nvEncRegisterAsyncEvent
nvEncUnregisterAsyncEvent
nvEncMapInputResource
nvEncUnmapInputResource
nvEncDestroyEncoder
nvEncInvalidateRefFrames
nvEncOpenEncodeSessionEx
nvEncRegisterResource
nvEncUnregisterResource
nvEncReconfigureEncoder
nvEncCreateMVBuffer
nvEncDestroyMVBuffer
nvEncRunMotionEstimationOnly
nvEncGetLastErrorString
nvEncSetIOCudaStreams
nvEncGetSequenceParamEx
```

<a id="nv-decoder-api-functions-traced-by-default"></a>
### NV Decoder API Functions Traced by Default

```
cuvidCreateVideoSource
cuvidCreateVideoSourceW
cuvidDestroyVideoSource
cuvidSetVideoSourceState
cudaVideoState
cuvidGetSourceVideoFormat
cuvidGetSourceAudioFormat
cuvidCreateVideoParser
cuvidParseVideoData
cuvidDestroyVideoParser
cuvidCreateDecoder
cuvidDestroyDecoder
cuvidDecodePicture
cuvidGetDecodeStatus
cuvidReconfigureDecoder
cuvidMapVideoFrame
cuvidUnmapVideoFrame
cuvidMapVideoFrame64
cuvidUnmapVideoFrame64
cuvidCtxLockCreate
cuvidCtxLockDestroy
cuvidCtxLock
cuvidCtxUnlock
```

<a id="nv-jpeg-api-functions-traced-by-default"></a>
### NV JPEG API Functions Traced by Default

```
nvjpegBufferDeviceCreate
nvjpegBufferDeviceDestroy
nvjpegBufferDeviceRetrieve
nvjpegBufferPinnedCreate
nvjpegBufferPinnedDestroy
nvjpegBufferPinnedRetrieve
nvjpegCreate
nvjpegCreateEx
nvjpegCreateSimple
nvjpegDecode
nvjpegDecodeBatched
nvjpegDecodeBatchedEx
nvjpegDecodeBatchedInitialize
nvjpegDecodeBatchedPreAllocate
nvjpegDecodeBatchedSupported
nvjpegDecodeBatchedSupportedEx
nvjpegDecodeJpeg
nvjpegDecodeJpegDevice
nvjpegDecodeJpegHost
nvjpegDecodeJpegTransferToDevice
nvjpegDecodeParamsCreate
nvjpegDecodeParamsDestroy
nvjpegDecodeParamsSetAllowCMYK
nvjpegDecodeParamsSetOutputFormat
nvjpegDecodeParamsSetROI
nvjpegDecodeParamsSetScaleFactor
nvjpegDecoderCreate
nvjpegDecoderDestroy
nvjpegDecoderJpegSupported
nvjpegDecoderStateCreate
nvjpegDestroy
nvjpegEncodeGetBufferSize
nvjpegEncodeImage
nvjpegEncodeRetrieveBitstream
nvjpegEncodeRetrieveBitstreamDevice
nvjpegEncoderParamsCopyHuffmanTables
nvjpegEncoderParamsCopyMetadata
nvjpegEncoderParamsCopyQuantizationTables
nvjpegEncoderParamsCreate
nvjpegEncoderParamsDestroy
nvjpegEncoderParamsSetEncoding
nvjpegEncoderParamsSetOptimizedHuffman
nvjpegEncoderParamsSetQuality
nvjpegEncoderParamsSetSamplingFactors
nvjpegEncoderStateCreate
nvjpegEncoderStateDestroy
nvjpegEncodeYUV,(nvjpegHandle_t handle
nvjpegGetCudartProperty
nvjpegGetDeviceMemoryPadding
nvjpegGetImageInfo
nvjpegGetPinnedMemoryPadding
nvjpegGetProperty
nvjpegJpegStateCreate
nvjpegJpegStateDestroy
nvjpegJpegStreamCreate
nvjpegJpegStreamDestroy
nvjpegJpegStreamGetChromaSubsampling
nvjpegJpegStreamGetComponentDimensions
nvjpegJpegStreamGetComponentsNum
nvjpegJpegStreamGetFrameDimensions
nvjpegJpegStreamGetJpegEncoding
nvjpegJpegStreamParse
nvjpegJpegStreamParseHeader
nvjpegSetDeviceMemoryPadding
nvjpegSetPinnedMemoryPadding
nvjpegStateAttachDeviceBuffer
nvjpegStateAttachPinnedBuffer
```
