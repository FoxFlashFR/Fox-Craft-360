.text
.globl __imp__DbgBreakPoint
__imp__DbgBreakPoint:
 jmp *rex_ptr+0(%rip)
.globl __imp__DbgPrint
__imp__DbgPrint:
 jmp *rex_ptr+8(%rip)
.globl __imp__EtxProducerLog
__imp__EtxProducerLog:
 jmp *rex_ptr+16(%rip)
.globl __imp__EtxProducerRegister
__imp__EtxProducerRegister:
 jmp *rex_ptr+24(%rip)
.globl __imp__EtxProducerUnregister
__imp__EtxProducerUnregister:
 jmp *rex_ptr+32(%rip)
.globl __imp__ExAllocatePool
__imp__ExAllocatePool:
 jmp *rex_ptr+40(%rip)
.globl __imp__ExAllocatePoolTypeWithTag
__imp__ExAllocatePoolTypeWithTag:
 jmp *rex_ptr+48(%rip)
.globl __imp__ExCreateThread
__imp__ExCreateThread:
 jmp *rex_ptr+56(%rip)
.globl __imp__ExFreePool
__imp__ExFreePool:
 jmp *rex_ptr+64(%rip)
.globl __imp__ExGetXConfigSetting
__imp__ExGetXConfigSetting:
 jmp *rex_ptr+72(%rip)
.globl __imp__ExRegisterTitleTerminateNotification
__imp__ExRegisterTitleTerminateNotification:
 jmp *rex_ptr+80(%rip)
.globl __imp__ExTerminateThread
__imp__ExTerminateThread:
 jmp *rex_ptr+88(%rip)
.globl __imp__FscGetCacheElementCount
__imp__FscGetCacheElementCount:
 jmp *rex_ptr+96(%rip)
.globl __imp__FscSetCacheElementCount
__imp__FscSetCacheElementCount:
 jmp *rex_ptr+104(%rip)
.globl __imp__HalReturnToFirmware
__imp__HalReturnToFirmware:
 jmp *rex_ptr+112(%rip)
.globl __imp__KeAcquireSpinLockAtRaisedIrql
__imp__KeAcquireSpinLockAtRaisedIrql:
 jmp *rex_ptr+120(%rip)
.globl __imp__KeBugCheck
__imp__KeBugCheck:
 jmp *rex_ptr+128(%rip)
.globl __imp__KeBugCheckEx
__imp__KeBugCheckEx:
 jmp *rex_ptr+136(%rip)
.globl __imp__KeDelayExecutionThread
__imp__KeDelayExecutionThread:
 jmp *rex_ptr+144(%rip)
.globl __imp__KeEnableFpuExceptions
__imp__KeEnableFpuExceptions:
 jmp *rex_ptr+152(%rip)
.globl __imp__KeEnterCriticalRegion
__imp__KeEnterCriticalRegion:
 jmp *rex_ptr+160(%rip)
.globl __imp__KeGetCurrentProcessType
__imp__KeGetCurrentProcessType:
 jmp *rex_ptr+168(%rip)
.globl __imp__KeInitializeDpc
__imp__KeInitializeDpc:
 jmp *rex_ptr+176(%rip)
.globl __imp__KeInitializeMutant
__imp__KeInitializeMutant:
 jmp *rex_ptr+184(%rip)
.globl __imp__KeInsertQueueDpc
__imp__KeInsertQueueDpc:
 jmp *rex_ptr+192(%rip)
.globl __imp__KeLeaveCriticalRegion
__imp__KeLeaveCriticalRegion:
 jmp *rex_ptr+200(%rip)
.globl __imp__KeLockL2
__imp__KeLockL2:
 jmp *rex_ptr+208(%rip)
.globl __imp__KeQueryBasePriorityThread
__imp__KeQueryBasePriorityThread:
 jmp *rex_ptr+216(%rip)
.globl __imp__KeQueryPerformanceFrequency
__imp__KeQueryPerformanceFrequency:
 jmp *rex_ptr+224(%rip)
.globl __imp__KeQuerySystemTime
__imp__KeQuerySystemTime:
 jmp *rex_ptr+232(%rip)
.globl __imp__KeReleaseMutant
__imp__KeReleaseMutant:
 jmp *rex_ptr+240(%rip)
.globl __imp__KeReleaseSpinLockFromRaisedIrql
__imp__KeReleaseSpinLockFromRaisedIrql:
 jmp *rex_ptr+248(%rip)
.globl __imp__KeResetEvent
__imp__KeResetEvent:
 jmp *rex_ptr+256(%rip)
.globl __imp__KeRestoreFloatingPointState
__imp__KeRestoreFloatingPointState:
 jmp *rex_ptr+264(%rip)
.globl __imp__KeResumeThread
__imp__KeResumeThread:
 jmp *rex_ptr+272(%rip)
.globl __imp__KeSaveFloatingPointState
__imp__KeSaveFloatingPointState:
 jmp *rex_ptr+280(%rip)
.globl __imp__KeSetAffinityThread
__imp__KeSetAffinityThread:
 jmp *rex_ptr+288(%rip)
.globl __imp__KeSetBasePriorityThread
__imp__KeSetBasePriorityThread:
 jmp *rex_ptr+296(%rip)
.globl __imp__KeSetCurrentProcessType
__imp__KeSetCurrentProcessType:
 jmp *rex_ptr+304(%rip)
.globl __imp__KeSetDisableBoostThread
__imp__KeSetDisableBoostThread:
 jmp *rex_ptr+312(%rip)
.globl __imp__KeSetEvent
__imp__KeSetEvent:
 jmp *rex_ptr+320(%rip)
.globl __imp__KeTlsAlloc
__imp__KeTlsAlloc:
 jmp *rex_ptr+328(%rip)
.globl __imp__KeTlsFree
__imp__KeTlsFree:
 jmp *rex_ptr+336(%rip)
.globl __imp__KeTlsGetValue
__imp__KeTlsGetValue:
 jmp *rex_ptr+344(%rip)
.globl __imp__KeTlsSetValue
__imp__KeTlsSetValue:
 jmp *rex_ptr+352(%rip)
.globl __imp__KeUnlockL2
__imp__KeUnlockL2:
 jmp *rex_ptr+360(%rip)
.globl __imp__KeWaitForMultipleObjects
__imp__KeWaitForMultipleObjects:
 jmp *rex_ptr+368(%rip)
.globl __imp__KeWaitForSingleObject
__imp__KeWaitForSingleObject:
 jmp *rex_ptr+376(%rip)
.globl __imp__KfAcquireSpinLock
__imp__KfAcquireSpinLock:
 jmp *rex_ptr+384(%rip)
.globl __imp__KfReleaseSpinLock
__imp__KfReleaseSpinLock:
 jmp *rex_ptr+392(%rip)
.globl __imp__KiApcNormalRoutineNop
__imp__KiApcNormalRoutineNop:
 jmp *rex_ptr+400(%rip)
.globl __imp__LDICreateDecompression
__imp__LDICreateDecompression:
 jmp *rex_ptr+408(%rip)
.globl __imp__LDIDecompress
__imp__LDIDecompress:
 jmp *rex_ptr+416(%rip)
.globl __imp__LDIDestroyDecompression
__imp__LDIDestroyDecompression:
 jmp *rex_ptr+424(%rip)
.globl __imp__LDIResetDecompression
__imp__LDIResetDecompression:
 jmp *rex_ptr+432(%rip)
.globl __imp__MmAllocatePhysicalMemoryEx
__imp__MmAllocatePhysicalMemoryEx:
 jmp *rex_ptr+440(%rip)
.globl __imp__MmFreePhysicalMemory
__imp__MmFreePhysicalMemory:
 jmp *rex_ptr+448(%rip)
.globl __imp__MmGetPhysicalAddress
__imp__MmGetPhysicalAddress:
 jmp *rex_ptr+456(%rip)
.globl __imp__MmMapIoSpace
__imp__MmMapIoSpace:
 jmp *rex_ptr+464(%rip)
.globl __imp__MmQueryAddressProtect
__imp__MmQueryAddressProtect:
 jmp *rex_ptr+472(%rip)
.globl __imp__MmQueryAllocationSize
__imp__MmQueryAllocationSize:
 jmp *rex_ptr+480(%rip)
.globl __imp__MmQueryStatistics
__imp__MmQueryStatistics:
 jmp *rex_ptr+488(%rip)
.globl __imp__MmSetAddressProtect
__imp__MmSetAddressProtect:
 jmp *rex_ptr+496(%rip)
.globl __imp__NetDll_WSACancelOverlappedIO
__imp__NetDll_WSACancelOverlappedIO:
 jmp *rex_ptr+504(%rip)
.globl __imp__NetDll_WSACleanup
__imp__NetDll_WSACleanup:
 jmp *rex_ptr+512(%rip)
.globl __imp__NetDll_WSACloseEvent
__imp__NetDll_WSACloseEvent:
 jmp *rex_ptr+520(%rip)
.globl __imp__NetDll_WSACreateEvent
__imp__NetDll_WSACreateEvent:
 jmp *rex_ptr+528(%rip)
.globl __imp__NetDll_WSAEventSelect
__imp__NetDll_WSAEventSelect:
 jmp *rex_ptr+536(%rip)
.globl __imp__NetDll_WSAGetLastError
__imp__NetDll_WSAGetLastError:
 jmp *rex_ptr+544(%rip)
.globl __imp__NetDll_WSAGetOverlappedResult
__imp__NetDll_WSAGetOverlappedResult:
 jmp *rex_ptr+552(%rip)
.globl __imp__NetDll_WSARecv
__imp__NetDll_WSARecv:
 jmp *rex_ptr+560(%rip)
.globl __imp__NetDll_WSARecvFrom
__imp__NetDll_WSARecvFrom:
 jmp *rex_ptr+568(%rip)
.globl __imp__NetDll_WSAResetEvent
__imp__NetDll_WSAResetEvent:
 jmp *rex_ptr+576(%rip)
.globl __imp__NetDll_WSASend
__imp__NetDll_WSASend:
 jmp *rex_ptr+584(%rip)
.globl __imp__NetDll_WSASendTo
__imp__NetDll_WSASendTo:
 jmp *rex_ptr+592(%rip)
.globl __imp__NetDll_WSASetEvent
__imp__NetDll_WSASetEvent:
 jmp *rex_ptr+600(%rip)
.globl __imp__NetDll_WSASetLastError
__imp__NetDll_WSASetLastError:
 jmp *rex_ptr+608(%rip)
.globl __imp__NetDll_WSAStartup
__imp__NetDll_WSAStartup:
 jmp *rex_ptr+616(%rip)
.globl __imp__NetDll_WSAWaitForMultipleEvents
__imp__NetDll_WSAWaitForMultipleEvents:
 jmp *rex_ptr+624(%rip)
.globl __imp__NetDll_XHttpCloseHandle
__imp__NetDll_XHttpCloseHandle:
 jmp *rex_ptr+632(%rip)
.globl __imp__NetDll_XHttpConnect
__imp__NetDll_XHttpConnect:
 jmp *rex_ptr+640(%rip)
.globl __imp__NetDll_XHttpCrackUrl
__imp__NetDll_XHttpCrackUrl:
 jmp *rex_ptr+648(%rip)
.globl __imp__NetDll_XHttpCrackUrlW
__imp__NetDll_XHttpCrackUrlW:
 jmp *rex_ptr+656(%rip)
.globl __imp__NetDll_XHttpCreateUrl
__imp__NetDll_XHttpCreateUrl:
 jmp *rex_ptr+664(%rip)
.globl __imp__NetDll_XHttpCreateUrlW
__imp__NetDll_XHttpCreateUrlW:
 jmp *rex_ptr+672(%rip)
.globl __imp__NetDll_XHttpDoWork
__imp__NetDll_XHttpDoWork:
 jmp *rex_ptr+680(%rip)
.globl __imp__NetDll_XHttpOpen
__imp__NetDll_XHttpOpen:
 jmp *rex_ptr+688(%rip)
.globl __imp__NetDll_XHttpOpenRequest
__imp__NetDll_XHttpOpenRequest:
 jmp *rex_ptr+696(%rip)
.globl __imp__NetDll_XHttpOpenRequestUsingMemory
__imp__NetDll_XHttpOpenRequestUsingMemory:
 jmp *rex_ptr+704(%rip)
.globl __imp__NetDll_XHttpQueryAuthSchemes
__imp__NetDll_XHttpQueryAuthSchemes:
 jmp *rex_ptr+712(%rip)
.globl __imp__NetDll_XHttpQueryHeaders
__imp__NetDll_XHttpQueryHeaders:
 jmp *rex_ptr+720(%rip)
.globl __imp__NetDll_XHttpQueryOption
__imp__NetDll_XHttpQueryOption:
 jmp *rex_ptr+728(%rip)
.globl __imp__NetDll_XHttpReadData
__imp__NetDll_XHttpReadData:
 jmp *rex_ptr+736(%rip)
.globl __imp__NetDll_XHttpReceiveResponse
__imp__NetDll_XHttpReceiveResponse:
 jmp *rex_ptr+744(%rip)
.globl __imp__NetDll_XHttpSendRequest
__imp__NetDll_XHttpSendRequest:
 jmp *rex_ptr+752(%rip)
.globl __imp__NetDll_XHttpSetCredentials
__imp__NetDll_XHttpSetCredentials:
 jmp *rex_ptr+760(%rip)
.globl __imp__NetDll_XHttpSetOption
__imp__NetDll_XHttpSetOption:
 jmp *rex_ptr+768(%rip)
.globl __imp__NetDll_XHttpSetStatusCallback
__imp__NetDll_XHttpSetStatusCallback:
 jmp *rex_ptr+776(%rip)
.globl __imp__NetDll_XHttpShutdown
__imp__NetDll_XHttpShutdown:
 jmp *rex_ptr+784(%rip)
.globl __imp__NetDll_XHttpStartup
__imp__NetDll_XHttpStartup:
 jmp *rex_ptr+792(%rip)
.globl __imp__NetDll_XHttpWriteData
__imp__NetDll_XHttpWriteData:
 jmp *rex_ptr+800(%rip)
.globl __imp__NetDll_XNetCleanup
__imp__NetDll_XNetCleanup:
 jmp *rex_ptr+808(%rip)
.globl __imp__NetDll_XNetConnect
__imp__NetDll_XNetConnect:
 jmp *rex_ptr+816(%rip)
.globl __imp__NetDll_XNetCreateKey
__imp__NetDll_XNetCreateKey:
 jmp *rex_ptr+824(%rip)
.globl __imp__NetDll_XNetDnsLookup
__imp__NetDll_XNetDnsLookup:
 jmp *rex_ptr+832(%rip)
.globl __imp__NetDll_XNetDnsRelease
__imp__NetDll_XNetDnsRelease:
 jmp *rex_ptr+840(%rip)
.globl __imp__NetDll_XNetDnsReverseLookup
__imp__NetDll_XNetDnsReverseLookup:
 jmp *rex_ptr+848(%rip)
.globl __imp__NetDll_XNetDnsReverseRelease
__imp__NetDll_XNetDnsReverseRelease:
 jmp *rex_ptr+856(%rip)
.globl __imp__NetDll_XNetGetBroadcastVersionStatus
__imp__NetDll_XNetGetBroadcastVersionStatus:
 jmp *rex_ptr+864(%rip)
.globl __imp__NetDll_XNetGetConnectStatus
__imp__NetDll_XNetGetConnectStatus:
 jmp *rex_ptr+872(%rip)
.globl __imp__NetDll_XNetGetDebugXnAddr
__imp__NetDll_XNetGetDebugXnAddr:
 jmp *rex_ptr+880(%rip)
.globl __imp__NetDll_XNetGetEthernetLinkStatus
__imp__NetDll_XNetGetEthernetLinkStatus:
 jmp *rex_ptr+888(%rip)
.globl __imp__NetDll_XNetGetOpt
__imp__NetDll_XNetGetOpt:
 jmp *rex_ptr+896(%rip)
.globl __imp__NetDll_XNetGetSystemLinkPort
__imp__NetDll_XNetGetSystemLinkPort:
 jmp *rex_ptr+904(%rip)
.globl __imp__NetDll_XNetGetTitleXnAddr
__imp__NetDll_XNetGetTitleXnAddr:
 jmp *rex_ptr+912(%rip)
.globl __imp__NetDll_XNetGetXnAddrPlatform
__imp__NetDll_XNetGetXnAddrPlatform:
 jmp *rex_ptr+920(%rip)
.globl __imp__NetDll_XNetInAddrToServer
__imp__NetDll_XNetInAddrToServer:
 jmp *rex_ptr+928(%rip)
.globl __imp__NetDll_XNetInAddrToString
__imp__NetDll_XNetInAddrToString:
 jmp *rex_ptr+936(%rip)
.globl __imp__NetDll_XNetInAddrToXnAddr
__imp__NetDll_XNetInAddrToXnAddr:
 jmp *rex_ptr+944(%rip)
.globl __imp__NetDll_XNetQosGetListenStats
__imp__NetDll_XNetQosGetListenStats:
 jmp *rex_ptr+952(%rip)
.globl __imp__NetDll_XNetQosListen
__imp__NetDll_XNetQosListen:
 jmp *rex_ptr+960(%rip)
.globl __imp__NetDll_XNetQosLookup
__imp__NetDll_XNetQosLookup:
 jmp *rex_ptr+968(%rip)
.globl __imp__NetDll_XNetQosRelease
__imp__NetDll_XNetQosRelease:
 jmp *rex_ptr+976(%rip)
.globl __imp__NetDll_XNetQosServiceLookup
__imp__NetDll_XNetQosServiceLookup:
 jmp *rex_ptr+984(%rip)
.globl __imp__NetDll_XNetRandom
__imp__NetDll_XNetRandom:
 jmp *rex_ptr+992(%rip)
.globl __imp__NetDll_XNetRegisterKey
__imp__NetDll_XNetRegisterKey:
 jmp *rex_ptr+1000(%rip)
.globl __imp__NetDll_XNetReplaceKey
__imp__NetDll_XNetReplaceKey:
 jmp *rex_ptr+1008(%rip)
.globl __imp__NetDll_XNetServerToInAddr
__imp__NetDll_XNetServerToInAddr:
 jmp *rex_ptr+1016(%rip)
.globl __imp__NetDll_XNetSetOpt
__imp__NetDll_XNetSetOpt:
 jmp *rex_ptr+1024(%rip)
.globl __imp__NetDll_XNetSetSystemLinkPort
__imp__NetDll_XNetSetSystemLinkPort:
 jmp *rex_ptr+1032(%rip)
.globl __imp__NetDll_XNetStartup
__imp__NetDll_XNetStartup:
 jmp *rex_ptr+1040(%rip)
.globl __imp__NetDll_XNetTsAddrToInAddr
__imp__NetDll_XNetTsAddrToInAddr:
 jmp *rex_ptr+1048(%rip)
.globl __imp__NetDll_XNetUnregisterInAddr
__imp__NetDll_XNetUnregisterInAddr:
 jmp *rex_ptr+1056(%rip)
.globl __imp__NetDll_XNetUnregisterKey
__imp__NetDll_XNetUnregisterKey:
 jmp *rex_ptr+1064(%rip)
.globl __imp__NetDll_XNetXnAddrToInAddr
__imp__NetDll_XNetXnAddrToInAddr:
 jmp *rex_ptr+1072(%rip)
.globl __imp__NetDll_XNetXnAddrToMachineId
__imp__NetDll_XNetXnAddrToMachineId:
 jmp *rex_ptr+1080(%rip)
.globl __imp__NetDll_XnpCapture
__imp__NetDll_XnpCapture:
 jmp *rex_ptr+1088(%rip)
.globl __imp__NetDll_XnpConfig
__imp__NetDll_XnpConfig:
 jmp *rex_ptr+1096(%rip)
.globl __imp__NetDll_XnpConfigUPnP
__imp__NetDll_XnpConfigUPnP:
 jmp *rex_ptr+1104(%rip)
.globl __imp__NetDll_XnpEthernetInterceptRecv
__imp__NetDll_XnpEthernetInterceptRecv:
 jmp *rex_ptr+1112(%rip)
.globl __imp__NetDll_XnpEthernetInterceptSetCallbacks
__imp__NetDll_XnpEthernetInterceptSetCallbacks:
 jmp *rex_ptr+1120(%rip)
.globl __imp__NetDll_XnpEthernetInterceptXmit
__imp__NetDll_XnpEthernetInterceptXmit:
 jmp *rex_ptr+1128(%rip)
.globl __imp__NetDll_XnpGetActiveSocketList
__imp__NetDll_XnpGetActiveSocketList:
 jmp *rex_ptr+1136(%rip)
.globl __imp__NetDll_XnpGetConfigStatus
__imp__NetDll_XnpGetConfigStatus:
 jmp *rex_ptr+1144(%rip)
.globl __imp__NetDll_XnpGetVlanXboxName
__imp__NetDll_XnpGetVlanXboxName:
 jmp *rex_ptr+1152(%rip)
.globl __imp__NetDll_XnpLoadConfigParams
__imp__NetDll_XnpLoadConfigParams:
 jmp *rex_ptr+1160(%rip)
.globl __imp__NetDll_XnpLoadMachineAccount
__imp__NetDll_XnpLoadMachineAccount:
 jmp *rex_ptr+1168(%rip)
.globl __imp__NetDll_XnpLogonClearQEvent
__imp__NetDll_XnpLogonClearQEvent:
 jmp *rex_ptr+1176(%rip)
.globl __imp__NetDll_XnpLogonGetQFlags
__imp__NetDll_XnpLogonGetQFlags:
 jmp *rex_ptr+1184(%rip)
.globl __imp__NetDll_XnpLogonGetQVals
__imp__NetDll_XnpLogonGetQVals:
 jmp *rex_ptr+1192(%rip)
.globl __imp__NetDll_XnpLogonGetStatus
__imp__NetDll_XnpLogonGetStatus:
 jmp *rex_ptr+1200(%rip)
.globl __imp__NetDll_XnpLogonSetPState
__imp__NetDll_XnpLogonSetPState:
 jmp *rex_ptr+1208(%rip)
.globl __imp__NetDll_XnpLogonSetQEvent
__imp__NetDll_XnpLogonSetQEvent:
 jmp *rex_ptr+1216(%rip)
.globl __imp__NetDll_XnpLogonSetQFlags
__imp__NetDll_XnpLogonSetQFlags:
 jmp *rex_ptr+1224(%rip)
.globl __imp__NetDll_XnpLogonSetQVals
__imp__NetDll_XnpLogonSetQVals:
 jmp *rex_ptr+1232(%rip)
.globl __imp__NetDll_XnpNoteSystemTime
__imp__NetDll_XnpNoteSystemTime:
 jmp *rex_ptr+1240(%rip)
.globl __imp__NetDll_XnpRegisterKeyForCallerType
__imp__NetDll_XnpRegisterKeyForCallerType:
 jmp *rex_ptr+1248(%rip)
.globl __imp__NetDll_XnpSaveConfigParams
__imp__NetDll_XnpSaveConfigParams:
 jmp *rex_ptr+1256(%rip)
.globl __imp__NetDll_XnpSaveMachineAccount
__imp__NetDll_XnpSaveMachineAccount:
 jmp *rex_ptr+1264(%rip)
.globl __imp__NetDll_XnpSetVlanXboxName
__imp__NetDll_XnpSetVlanXboxName:
 jmp *rex_ptr+1272(%rip)
.globl __imp__NetDll_XnpUnregisterKeyForCallerType
__imp__NetDll_XnpUnregisterKeyForCallerType:
 jmp *rex_ptr+1280(%rip)
.globl __imp__NetDll___WSAFDIsSet
__imp__NetDll___WSAFDIsSet:
 jmp *rex_ptr+1288(%rip)
.globl __imp__NetDll_accept
__imp__NetDll_accept:
 jmp *rex_ptr+1296(%rip)
.globl __imp__NetDll_bind
__imp__NetDll_bind:
 jmp *rex_ptr+1304(%rip)
.globl __imp__NetDll_closesocket
__imp__NetDll_closesocket:
 jmp *rex_ptr+1312(%rip)
.globl __imp__NetDll_connect
__imp__NetDll_connect:
 jmp *rex_ptr+1320(%rip)
.globl __imp__NetDll_getpeername
__imp__NetDll_getpeername:
 jmp *rex_ptr+1328(%rip)
.globl __imp__NetDll_getsockname
__imp__NetDll_getsockname:
 jmp *rex_ptr+1336(%rip)
.globl __imp__NetDll_getsockopt
__imp__NetDll_getsockopt:
 jmp *rex_ptr+1344(%rip)
.globl __imp__NetDll_inet_addr
__imp__NetDll_inet_addr:
 jmp *rex_ptr+1352(%rip)
.globl __imp__NetDll_ioctlsocket
__imp__NetDll_ioctlsocket:
 jmp *rex_ptr+1360(%rip)
.globl __imp__NetDll_listen
__imp__NetDll_listen:
 jmp *rex_ptr+1368(%rip)
.globl __imp__NetDll_recv
__imp__NetDll_recv:
 jmp *rex_ptr+1376(%rip)
.globl __imp__NetDll_recvfrom
__imp__NetDll_recvfrom:
 jmp *rex_ptr+1384(%rip)
.globl __imp__NetDll_select
__imp__NetDll_select:
 jmp *rex_ptr+1392(%rip)
.globl __imp__NetDll_send
__imp__NetDll_send:
 jmp *rex_ptr+1400(%rip)
.globl __imp__NetDll_sendto
__imp__NetDll_sendto:
 jmp *rex_ptr+1408(%rip)
.globl __imp__NetDll_setsockopt
__imp__NetDll_setsockopt:
 jmp *rex_ptr+1416(%rip)
.globl __imp__NetDll_shutdown
__imp__NetDll_shutdown:
 jmp *rex_ptr+1424(%rip)
.globl __imp__NetDll_socket
__imp__NetDll_socket:
 jmp *rex_ptr+1432(%rip)
.globl __imp__NtAllocateVirtualMemory
__imp__NtAllocateVirtualMemory:
 jmp *rex_ptr+1440(%rip)
.globl __imp__NtCancelTimer
__imp__NtCancelTimer:
 jmp *rex_ptr+1448(%rip)
.globl __imp__NtClearEvent
__imp__NtClearEvent:
 jmp *rex_ptr+1456(%rip)
.globl __imp__NtClose
__imp__NtClose:
 jmp *rex_ptr+1464(%rip)
.globl __imp__NtCreateEvent
__imp__NtCreateEvent:
 jmp *rex_ptr+1472(%rip)
.globl __imp__NtCreateFile
__imp__NtCreateFile:
 jmp *rex_ptr+1480(%rip)
.globl __imp__NtCreateSemaphore
__imp__NtCreateSemaphore:
 jmp *rex_ptr+1488(%rip)
.globl __imp__NtCreateTimer
__imp__NtCreateTimer:
 jmp *rex_ptr+1496(%rip)
.globl __imp__NtDeviceIoControlFile
__imp__NtDeviceIoControlFile:
 jmp *rex_ptr+1504(%rip)
.globl __imp__NtDuplicateObject
__imp__NtDuplicateObject:
 jmp *rex_ptr+1512(%rip)
.globl __imp__NtFlushBuffersFile
__imp__NtFlushBuffersFile:
 jmp *rex_ptr+1520(%rip)
.globl __imp__NtFreeVirtualMemory
__imp__NtFreeVirtualMemory:
 jmp *rex_ptr+1528(%rip)
.globl __imp__NtOpenFile
__imp__NtOpenFile:
 jmp *rex_ptr+1536(%rip)
.globl __imp__NtProtectVirtualMemory
__imp__NtProtectVirtualMemory:
 jmp *rex_ptr+1544(%rip)
.globl __imp__NtPulseEvent
__imp__NtPulseEvent:
 jmp *rex_ptr+1552(%rip)
.globl __imp__NtQueryDirectoryFile
__imp__NtQueryDirectoryFile:
 jmp *rex_ptr+1560(%rip)
.globl __imp__NtQueryFullAttributesFile
__imp__NtQueryFullAttributesFile:
 jmp *rex_ptr+1568(%rip)
.globl __imp__NtQueryInformationFile
__imp__NtQueryInformationFile:
 jmp *rex_ptr+1576(%rip)
.globl __imp__NtQueryVirtualMemory
__imp__NtQueryVirtualMemory:
 jmp *rex_ptr+1584(%rip)
.globl __imp__NtQueryVolumeInformationFile
__imp__NtQueryVolumeInformationFile:
 jmp *rex_ptr+1592(%rip)
.globl __imp__NtQueueApcThread
__imp__NtQueueApcThread:
 jmp *rex_ptr+1600(%rip)
.globl __imp__NtReadFile
__imp__NtReadFile:
 jmp *rex_ptr+1608(%rip)
.globl __imp__NtReadFileScatter
__imp__NtReadFileScatter:
 jmp *rex_ptr+1616(%rip)
.globl __imp__NtReleaseSemaphore
__imp__NtReleaseSemaphore:
 jmp *rex_ptr+1624(%rip)
.globl __imp__NtResumeThread
__imp__NtResumeThread:
 jmp *rex_ptr+1632(%rip)
.globl __imp__NtSetEvent
__imp__NtSetEvent:
 jmp *rex_ptr+1640(%rip)
.globl __imp__NtSetInformationFile
__imp__NtSetInformationFile:
 jmp *rex_ptr+1648(%rip)
.globl __imp__NtSetTimerEx
__imp__NtSetTimerEx:
 jmp *rex_ptr+1656(%rip)
.globl __imp__NtSignalAndWaitForSingleObjectEx
__imp__NtSignalAndWaitForSingleObjectEx:
 jmp *rex_ptr+1664(%rip)
.globl __imp__NtSuspendThread
__imp__NtSuspendThread:
 jmp *rex_ptr+1672(%rip)
.globl __imp__NtWaitForMultipleObjectsEx
__imp__NtWaitForMultipleObjectsEx:
 jmp *rex_ptr+1680(%rip)
.globl __imp__NtWaitForSingleObjectEx
__imp__NtWaitForSingleObjectEx:
 jmp *rex_ptr+1688(%rip)
.globl __imp__NtWriteFile
__imp__NtWriteFile:
 jmp *rex_ptr+1696(%rip)
.globl __imp__NtWriteFileGather
__imp__NtWriteFileGather:
 jmp *rex_ptr+1704(%rip)
.globl __imp__NtYieldExecution
__imp__NtYieldExecution:
 jmp *rex_ptr+1712(%rip)
.globl __imp__ObCreateObject
__imp__ObCreateObject:
 jmp *rex_ptr+1720(%rip)
.globl __imp__ObCreateSymbolicLink
__imp__ObCreateSymbolicLink:
 jmp *rex_ptr+1728(%rip)
.globl __imp__ObDeleteSymbolicLink
__imp__ObDeleteSymbolicLink:
 jmp *rex_ptr+1736(%rip)
.globl __imp__ObDereferenceObject
__imp__ObDereferenceObject:
 jmp *rex_ptr+1744(%rip)
.globl __imp__ObLookupThreadByThreadId
__imp__ObLookupThreadByThreadId:
 jmp *rex_ptr+1752(%rip)
.globl __imp__ObOpenObjectByName
__imp__ObOpenObjectByName:
 jmp *rex_ptr+1760(%rip)
.globl __imp__ObOpenObjectByPointer
__imp__ObOpenObjectByPointer:
 jmp *rex_ptr+1768(%rip)
.globl __imp__ObReferenceObjectByHandle
__imp__ObReferenceObjectByHandle:
 jmp *rex_ptr+1776(%rip)
.globl __imp__PsCamDeviceRequest
__imp__PsCamDeviceRequest:
 jmp *rex_ptr+1784(%rip)
.globl __imp__RtlCaptureContext
__imp__RtlCaptureContext:
 jmp *rex_ptr+1792(%rip)
.globl __imp__RtlCompareMemory
__imp__RtlCompareMemory:
 jmp *rex_ptr+1800(%rip)
.globl __imp__RtlCompareMemoryUlong
__imp__RtlCompareMemoryUlong:
 jmp *rex_ptr+1808(%rip)
.globl __imp__RtlEnterCriticalSection
__imp__RtlEnterCriticalSection:
 jmp *rex_ptr+1816(%rip)
.globl __imp__RtlFillMemoryUlong
__imp__RtlFillMemoryUlong:
 jmp *rex_ptr+1824(%rip)
.globl __imp__RtlFreeAnsiString
__imp__RtlFreeAnsiString:
 jmp *rex_ptr+1832(%rip)
.globl __imp__RtlImageXexHeaderField
__imp__RtlImageXexHeaderField:
 jmp *rex_ptr+1840(%rip)
.globl __imp__RtlInitAnsiString
__imp__RtlInitAnsiString:
 jmp *rex_ptr+1848(%rip)
.globl __imp__RtlInitUnicodeString
__imp__RtlInitUnicodeString:
 jmp *rex_ptr+1856(%rip)
.globl __imp__RtlInitializeCriticalSection
__imp__RtlInitializeCriticalSection:
 jmp *rex_ptr+1864(%rip)
.globl __imp__RtlInitializeCriticalSectionAndSpinCount
__imp__RtlInitializeCriticalSectionAndSpinCount:
 jmp *rex_ptr+1872(%rip)
.globl __imp__RtlLeaveCriticalSection
__imp__RtlLeaveCriticalSection:
 jmp *rex_ptr+1880(%rip)
.globl __imp__RtlMultiByteToUnicodeN
__imp__RtlMultiByteToUnicodeN:
 jmp *rex_ptr+1888(%rip)
.globl __imp__RtlNtStatusToDosError
__imp__RtlNtStatusToDosError:
 jmp *rex_ptr+1896(%rip)
.globl __imp__RtlRaiseException
__imp__RtlRaiseException:
 jmp *rex_ptr+1904(%rip)
.globl __imp__RtlTimeFieldsToTime
__imp__RtlTimeFieldsToTime:
 jmp *rex_ptr+1912(%rip)
.globl __imp__RtlTimeToTimeFields
__imp__RtlTimeToTimeFields:
 jmp *rex_ptr+1920(%rip)
.globl __imp__RtlTryEnterCriticalSection
__imp__RtlTryEnterCriticalSection:
 jmp *rex_ptr+1928(%rip)
.globl __imp__RtlUnicodeStringToAnsiString
__imp__RtlUnicodeStringToAnsiString:
 jmp *rex_ptr+1936(%rip)
.globl __imp__RtlUnicodeToMultiByteN
__imp__RtlUnicodeToMultiByteN:
 jmp *rex_ptr+1944(%rip)
.globl __imp__RtlUnwind
__imp__RtlUnwind:
 jmp *rex_ptr+1952(%rip)
.globl __imp__VdCallGraphicsNotificationRoutines
__imp__VdCallGraphicsNotificationRoutines:
 jmp *rex_ptr+1960(%rip)
.globl __imp__VdEnableDisableClockGating
__imp__VdEnableDisableClockGating:
 jmp *rex_ptr+1968(%rip)
.globl __imp__VdEnableRingBufferRPtrWriteBack
__imp__VdEnableRingBufferRPtrWriteBack:
 jmp *rex_ptr+1976(%rip)
.globl __imp__VdGetCurrentDisplayGamma
__imp__VdGetCurrentDisplayGamma:
 jmp *rex_ptr+1984(%rip)
.globl __imp__VdGetCurrentDisplayInformation
__imp__VdGetCurrentDisplayInformation:
 jmp *rex_ptr+1992(%rip)
.globl __imp__VdGetSystemCommandBuffer
__imp__VdGetSystemCommandBuffer:
 jmp *rex_ptr+2000(%rip)
.globl __imp__VdInitializeEngines
__imp__VdInitializeEngines:
 jmp *rex_ptr+2008(%rip)
.globl __imp__VdInitializeRingBuffer
__imp__VdInitializeRingBuffer:
 jmp *rex_ptr+2016(%rip)
.globl __imp__VdInitializeScalerCommandBuffer
__imp__VdInitializeScalerCommandBuffer:
 jmp *rex_ptr+2024(%rip)
.globl __imp__VdIsHSIOTrainingSucceeded
__imp__VdIsHSIOTrainingSucceeded:
 jmp *rex_ptr+2032(%rip)
.globl __imp__VdPersistDisplay
__imp__VdPersistDisplay:
 jmp *rex_ptr+2040(%rip)
.globl __imp__VdQuerySystemCommandBuffer
__imp__VdQuerySystemCommandBuffer:
 jmp *rex_ptr+2048(%rip)
.globl __imp__VdQueryVideoFlags
__imp__VdQueryVideoFlags:
 jmp *rex_ptr+2056(%rip)
.globl __imp__VdQueryVideoMode
__imp__VdQueryVideoMode:
 jmp *rex_ptr+2064(%rip)
.globl __imp__VdRetrainEDRAM
__imp__VdRetrainEDRAM:
 jmp *rex_ptr+2072(%rip)
.globl __imp__VdRetrainEDRAMWorker
__imp__VdRetrainEDRAMWorker:
 jmp *rex_ptr+2080(%rip)
.globl __imp__VdSetDisplayMode
__imp__VdSetDisplayMode:
 jmp *rex_ptr+2088(%rip)
.globl __imp__VdSetDisplayModeOverride
__imp__VdSetDisplayModeOverride:
 jmp *rex_ptr+2096(%rip)
.globl __imp__VdSetGraphicsInterruptCallback
__imp__VdSetGraphicsInterruptCallback:
 jmp *rex_ptr+2104(%rip)
.globl __imp__VdSetSystemCommandBuffer
__imp__VdSetSystemCommandBuffer:
 jmp *rex_ptr+2112(%rip)
.globl __imp__VdSetSystemCommandBufferGpuIdentifierAddress
__imp__VdSetSystemCommandBufferGpuIdentifierAddress:
 jmp *rex_ptr+2120(%rip)
.globl __imp__VdShutdownEngines
__imp__VdShutdownEngines:
 jmp *rex_ptr+2128(%rip)
.globl __imp__VdSwap
__imp__VdSwap:
 jmp *rex_ptr+2136(%rip)
.globl __imp__XAudioEnableDucker
__imp__XAudioEnableDucker:
 jmp *rex_ptr+2144(%rip)
.globl __imp__XAudioGetDuckerAttackTime
__imp__XAudioGetDuckerAttackTime:
 jmp *rex_ptr+2152(%rip)
.globl __imp__XAudioGetDuckerHoldTime
__imp__XAudioGetDuckerHoldTime:
 jmp *rex_ptr+2160(%rip)
.globl __imp__XAudioGetDuckerLevel
__imp__XAudioGetDuckerLevel:
 jmp *rex_ptr+2168(%rip)
.globl __imp__XAudioGetDuckerReleaseTime
__imp__XAudioGetDuckerReleaseTime:
 jmp *rex_ptr+2176(%rip)
.globl __imp__XAudioGetDuckerThreshold
__imp__XAudioGetDuckerThreshold:
 jmp *rex_ptr+2184(%rip)
.globl __imp__XAudioGetSpeakerConfig
__imp__XAudioGetSpeakerConfig:
 jmp *rex_ptr+2192(%rip)
.globl __imp__XAudioGetVoiceCategoryVolume
__imp__XAudioGetVoiceCategoryVolume:
 jmp *rex_ptr+2200(%rip)
.globl __imp__XAudioRegisterRenderDriverClient
__imp__XAudioRegisterRenderDriverClient:
 jmp *rex_ptr+2208(%rip)
.globl __imp__XAudioSubmitRenderDriverFrame
__imp__XAudioSubmitRenderDriverFrame:
 jmp *rex_ptr+2216(%rip)
.globl __imp__XAudioUnregisterRenderDriverClient
__imp__XAudioUnregisterRenderDriverClient:
 jmp *rex_ptr+2224(%rip)
.globl __imp__XGetAVPack
__imp__XGetAVPack:
 jmp *rex_ptr+2232(%rip)
.globl __imp__XGetGameRegion
__imp__XGetGameRegion:
 jmp *rex_ptr+2240(%rip)
.globl __imp__XGetLanguage
__imp__XGetLanguage:
 jmp *rex_ptr+2248(%rip)
.globl __imp__XGetVideoCapabilities
__imp__XGetVideoCapabilities:
 jmp *rex_ptr+2256(%rip)
.globl __imp__XGetVideoMode
__imp__XGetVideoMode:
 jmp *rex_ptr+2264(%rip)
.globl __imp__XMACreateContext
__imp__XMACreateContext:
 jmp *rex_ptr+2272(%rip)
.globl __imp__XMAReleaseContext
__imp__XMAReleaseContext:
 jmp *rex_ptr+2280(%rip)
.globl __imp__XMsgCancelIORequest
__imp__XMsgCancelIORequest:
 jmp *rex_ptr+2288(%rip)
.globl __imp__XMsgCompleteIORequest
__imp__XMsgCompleteIORequest:
 jmp *rex_ptr+2296(%rip)
.globl __imp__XMsgInProcessCall
__imp__XMsgInProcessCall:
 jmp *rex_ptr+2304(%rip)
.globl __imp__XMsgStartIORequest
__imp__XMsgStartIORequest:
 jmp *rex_ptr+2312(%rip)
.globl __imp__XMsgSystemProcessCall
__imp__XMsgSystemProcessCall:
 jmp *rex_ptr+2320(%rip)
.globl __imp__XNetLogonGetMachineID
__imp__XNetLogonGetMachineID:
 jmp *rex_ptr+2328(%rip)
.globl __imp__XNetLogonGetTitleID
__imp__XNetLogonGetTitleID:
 jmp *rex_ptr+2336(%rip)
.globl __imp__XNotifyGetNext
__imp__XNotifyGetNext:
 jmp *rex_ptr+2344(%rip)
.globl __imp__XNotifyPositionUI
__imp__XNotifyPositionUI:
 jmp *rex_ptr+2352(%rip)
.globl __imp__XamAlloc
__imp__XamAlloc:
 jmp *rex_ptr+2360(%rip)
.globl __imp__XamAllocEx
__imp__XamAllocEx:
 jmp *rex_ptr+2368(%rip)
.globl __imp__XamAvatarGenerateMipMaps
__imp__XamAvatarGenerateMipMaps:
 jmp *rex_ptr+2376(%rip)
.globl __imp__XamAvatarGetAssets
__imp__XamAvatarGetAssets:
 jmp *rex_ptr+2384(%rip)
.globl __imp__XamAvatarGetAssetsResultSize
__imp__XamAvatarGetAssetsResultSize:
 jmp *rex_ptr+2392(%rip)
.globl __imp__XamAvatarGetManifestLocalUser
__imp__XamAvatarGetManifestLocalUser:
 jmp *rex_ptr+2400(%rip)
.globl __imp__XamAvatarGetManifestsByXuid
__imp__XamAvatarGetManifestsByXuid:
 jmp *rex_ptr+2408(%rip)
.globl __imp__XamAvatarGetMetadataRandom
__imp__XamAvatarGetMetadataRandom:
 jmp *rex_ptr+2416(%rip)
.globl __imp__XamAvatarGetMetadataSignedOutProfile
__imp__XamAvatarGetMetadataSignedOutProfile:
 jmp *rex_ptr+2424(%rip)
.globl __imp__XamAvatarGetMetadataSignedOutProfileCount
__imp__XamAvatarGetMetadataSignedOutProfileCount:
 jmp *rex_ptr+2432(%rip)
.globl __imp__XamAvatarInitialize
__imp__XamAvatarInitialize:
 jmp *rex_ptr+2440(%rip)
.globl __imp__XamAvatarLoadAnimation
__imp__XamAvatarLoadAnimation:
 jmp *rex_ptr+2448(%rip)
.globl __imp__XamAvatarManifestGetBodyType
__imp__XamAvatarManifestGetBodyType:
 jmp *rex_ptr+2456(%rip)
.globl __imp__XamAvatarSetCustomAsset
__imp__XamAvatarSetCustomAsset:
 jmp *rex_ptr+2464(%rip)
.globl __imp__XamAvatarShutdown
__imp__XamAvatarShutdown:
 jmp *rex_ptr+2472(%rip)
.globl __imp__XamBackgroundDownloadGetMode
__imp__XamBackgroundDownloadGetMode:
 jmp *rex_ptr+2480(%rip)
.globl __imp__XamBackgroundDownloadSetMode
__imp__XamBackgroundDownloadSetMode:
 jmp *rex_ptr+2488(%rip)
.globl __imp__XamCacheCloseFile
__imp__XamCacheCloseFile:
 jmp *rex_ptr+2496(%rip)
.globl __imp__XamCacheOpenFile
__imp__XamCacheOpenFile:
 jmp *rex_ptr+2504(%rip)
.globl __imp__XamCacheReset
__imp__XamCacheReset:
 jmp *rex_ptr+2512(%rip)
.globl __imp__XamContentClose
__imp__XamContentClose:
 jmp *rex_ptr+2520(%rip)
.globl __imp__XamContentCreateDeviceEnumerator
__imp__XamContentCreateDeviceEnumerator:
 jmp *rex_ptr+2528(%rip)
.globl __imp__XamContentCreateEnumerator
__imp__XamContentCreateEnumerator:
 jmp *rex_ptr+2536(%rip)
.globl __imp__XamContentCreateEx
__imp__XamContentCreateEx:
 jmp *rex_ptr+2544(%rip)
.globl __imp__XamContentDelete
__imp__XamContentDelete:
 jmp *rex_ptr+2552(%rip)
.globl __imp__XamContentFlush
__imp__XamContentFlush:
 jmp *rex_ptr+2560(%rip)
.globl __imp__XamContentGetCreator
__imp__XamContentGetCreator:
 jmp *rex_ptr+2568(%rip)
.globl __imp__XamContentGetDeviceData
__imp__XamContentGetDeviceData:
 jmp *rex_ptr+2576(%rip)
.globl __imp__XamContentGetDeviceName
__imp__XamContentGetDeviceName:
 jmp *rex_ptr+2584(%rip)
.globl __imp__XamContentGetDeviceState
__imp__XamContentGetDeviceState:
 jmp *rex_ptr+2592(%rip)
.globl __imp__XamContentGetLicenseMask
__imp__XamContentGetLicenseMask:
 jmp *rex_ptr+2600(%rip)
.globl __imp__XamContentGetThumbnail
__imp__XamContentGetThumbnail:
 jmp *rex_ptr+2608(%rip)
.globl __imp__XamContentInstall
__imp__XamContentInstall:
 jmp *rex_ptr+2616(%rip)
.globl __imp__XamContentLaunchImage
__imp__XamContentLaunchImage:
 jmp *rex_ptr+2624(%rip)
.globl __imp__XamContentOpenFile
__imp__XamContentOpenFile:
 jmp *rex_ptr+2632(%rip)
.globl __imp__XamContentResolve
__imp__XamContentResolve:
 jmp *rex_ptr+2640(%rip)
.globl __imp__XamContentSetThumbnail
__imp__XamContentSetThumbnail:
 jmp *rex_ptr+2648(%rip)
.globl __imp__XamCreateEnumeratorHandle
__imp__XamCreateEnumeratorHandle:
 jmp *rex_ptr+2656(%rip)
.globl __imp__XamEnumerate
__imp__XamEnumerate:
 jmp *rex_ptr+2664(%rip)
.globl __imp__XamFree
__imp__XamFree:
 jmp *rex_ptr+2672(%rip)
.globl __imp__XamFreeToken
__imp__XamFreeToken:
 jmp *rex_ptr+2680(%rip)
.globl __imp__XamGetActiveDashAppInfo
__imp__XamGetActiveDashAppInfo:
 jmp *rex_ptr+2688(%rip)
.globl __imp__XamGetAppliesTo
__imp__XamGetAppliesTo:
 jmp *rex_ptr+2696(%rip)
.globl __imp__XamGetCurrentTitleId
__imp__XamGetCurrentTitleId:
 jmp *rex_ptr+2704(%rip)
.globl __imp__XamGetExecutionId
__imp__XamGetExecutionId:
 jmp *rex_ptr+2712(%rip)
.globl __imp__XamGetOverlappedResult
__imp__XamGetOverlappedResult:
 jmp *rex_ptr+2720(%rip)
.globl __imp__XamGetPrivateEnumStructureFromHandle
__imp__XamGetPrivateEnumStructureFromHandle:
 jmp *rex_ptr+2728(%rip)
.globl __imp__XamGetSystemVersion
__imp__XamGetSystemVersion:
 jmp *rex_ptr+2736(%rip)
.globl __imp__XamGetToken
__imp__XamGetToken:
 jmp *rex_ptr+2744(%rip)
.globl __imp__XamInputGetCapabilities
__imp__XamInputGetCapabilities:
 jmp *rex_ptr+2752(%rip)
.globl __imp__XamInputGetKeystrokeEx
__imp__XamInputGetKeystrokeEx:
 jmp *rex_ptr+2760(%rip)
.globl __imp__XamInputGetState
__imp__XamInputGetState:
 jmp *rex_ptr+2768(%rip)
.globl __imp__XamInputSetState
__imp__XamInputSetState:
 jmp *rex_ptr+2776(%rip)
.globl __imp__XamIsUIActive
__imp__XamIsUIActive:
 jmp *rex_ptr+2784(%rip)
.globl __imp__XamLoaderGetLaunchData
__imp__XamLoaderGetLaunchData:
 jmp *rex_ptr+2792(%rip)
.globl __imp__XamLoaderGetLaunchDataSize
__imp__XamLoaderGetLaunchDataSize:
 jmp *rex_ptr+2800(%rip)
.globl __imp__XamLoaderLaunchTitle
__imp__XamLoaderLaunchTitle:
 jmp *rex_ptr+2808(%rip)
.globl __imp__XamLoaderSetLaunchData
__imp__XamLoaderSetLaunchData:
 jmp *rex_ptr+2816(%rip)
.globl __imp__XamLoaderTerminateTitle
__imp__XamLoaderTerminateTitle:
 jmp *rex_ptr+2824(%rip)
.globl __imp__XamNotifyCreateListener
__imp__XamNotifyCreateListener:
 jmp *rex_ptr+2832(%rip)
.globl __imp__XamNuiCameraElevationGetAngle
__imp__XamNuiCameraElevationGetAngle:
 jmp *rex_ptr+2840(%rip)
.globl __imp__XamNuiCameraElevationSetAngle
__imp__XamNuiCameraElevationSetAngle:
 jmp *rex_ptr+2848(%rip)
.globl __imp__XamNuiCameraElevationStopMovement
__imp__XamNuiCameraElevationStopMovement:
 jmp *rex_ptr+2856(%rip)
.globl __imp__XamNuiCameraRememberFloor
__imp__XamNuiCameraRememberFloor:
 jmp *rex_ptr+2864(%rip)
.globl __imp__XamNuiCameraTiltGetStatus
__imp__XamNuiCameraTiltGetStatus:
 jmp *rex_ptr+2872(%rip)
.globl __imp__XamNuiCameraTiltReportStatus
__imp__XamNuiCameraTiltReportStatus:
 jmp *rex_ptr+2880(%rip)
.globl __imp__XamNuiCameraTiltSetCallback
__imp__XamNuiCameraTiltSetCallback:
 jmp *rex_ptr+2888(%rip)
.globl __imp__XamNuiGetDeviceStatus
__imp__XamNuiGetDeviceStatus:
 jmp *rex_ptr+2896(%rip)
.globl __imp__XamNuiIdentityGetSessionId
__imp__XamNuiIdentityGetSessionId:
 jmp *rex_ptr+2904(%rip)
.globl __imp__XamParseGamerTileKey
__imp__XamParseGamerTileKey:
 jmp *rex_ptr+2912(%rip)
.globl __imp__XamProfileCreateEnumerator
__imp__XamProfileCreateEnumerator:
 jmp *rex_ptr+2920(%rip)
.globl __imp__XamProfileEnumerate
__imp__XamProfileEnumerate:
 jmp *rex_ptr+2928(%rip)
.globl __imp__XamQueryLiveHiveA
__imp__XamQueryLiveHiveA:
 jmp *rex_ptr+2936(%rip)
.globl __imp__XamReadBiometricData
__imp__XamReadBiometricData:
 jmp *rex_ptr+2944(%rip)
.globl __imp__XamReadString
__imp__XamReadString:
 jmp *rex_ptr+2952(%rip)
.globl __imp__XamReadTileToTexture
__imp__XamReadTileToTexture:
 jmp *rex_ptr+2960(%rip)
.globl __imp__XamSessionCreateHandle
__imp__XamSessionCreateHandle:
 jmp *rex_ptr+2968(%rip)
.globl __imp__XamSessionRefObjByHandle
__imp__XamSessionRefObjByHandle:
 jmp *rex_ptr+2976(%rip)
.globl __imp__XamShowAchievementsUI
__imp__XamShowAchievementsUI:
 jmp *rex_ptr+2984(%rip)
.globl __imp__XamShowCustomMessageComposeUI
__imp__XamShowCustomMessageComposeUI:
 jmp *rex_ptr+2992(%rip)
.globl __imp__XamShowCustomPlayerListUI
__imp__XamShowCustomPlayerListUI:
 jmp *rex_ptr+3000(%rip)
.globl __imp__XamShowDeviceSelectorUI
__imp__XamShowDeviceSelectorUI:
 jmp *rex_ptr+3008(%rip)
.globl __imp__XamShowDirtyDiscErrorUI
__imp__XamShowDirtyDiscErrorUI:
 jmp *rex_ptr+3016(%rip)
.globl __imp__XamShowFriendRequestUI
__imp__XamShowFriendRequestUI:
 jmp *rex_ptr+3024(%rip)
.globl __imp__XamShowFriendsUI
__imp__XamShowFriendsUI:
 jmp *rex_ptr+3032(%rip)
.globl __imp__XamShowGameInviteUI
__imp__XamShowGameInviteUI:
 jmp *rex_ptr+3040(%rip)
.globl __imp__XamShowGameVoiceChannelUI
__imp__XamShowGameVoiceChannelUI:
 jmp *rex_ptr+3048(%rip)
.globl __imp__XamShowGamerCardUIForXUID
__imp__XamShowGamerCardUIForXUID:
 jmp *rex_ptr+3056(%rip)
.globl __imp__XamShowGoldUpgradeUI
__imp__XamShowGoldUpgradeUI:
 jmp *rex_ptr+3064(%rip)
.globl __imp__XamShowKeyboardUI
__imp__XamShowKeyboardUI:
 jmp *rex_ptr+3072(%rip)
.globl __imp__XamShowMarketplaceDownloadItemsUI
__imp__XamShowMarketplaceDownloadItemsUI:
 jmp *rex_ptr+3080(%rip)
.globl __imp__XamShowMarketplaceUI
__imp__XamShowMarketplaceUI:
 jmp *rex_ptr+3088(%rip)
.globl __imp__XamShowMessageBoxUI
__imp__XamShowMessageBoxUI:
 jmp *rex_ptr+3096(%rip)
.globl __imp__XamShowMessageBoxUIEx
__imp__XamShowMessageBoxUIEx:
 jmp *rex_ptr+3104(%rip)
.globl __imp__XamShowMessageComposeUI
__imp__XamShowMessageComposeUI:
 jmp *rex_ptr+3112(%rip)
.globl __imp__XamShowMessagesUI
__imp__XamShowMessagesUI:
 jmp *rex_ptr+3120(%rip)
.globl __imp__XamShowPlayerReviewUI
__imp__XamShowPlayerReviewUI:
 jmp *rex_ptr+3128(%rip)
.globl __imp__XamShowPlayersUI
__imp__XamShowPlayersUI:
 jmp *rex_ptr+3136(%rip)
.globl __imp__XamShowQuickChatUI
__imp__XamShowQuickChatUI:
 jmp *rex_ptr+3144(%rip)
.globl __imp__XamShowSigninUI
__imp__XamShowSigninUI:
 jmp *rex_ptr+3152(%rip)
.globl __imp__XamShowSigninUIp
__imp__XamShowSigninUIp:
 jmp *rex_ptr+3160(%rip)
.globl __imp__XamShowVoiceMailUI
__imp__XamShowVoiceMailUI:
 jmp *rex_ptr+3168(%rip)
.globl __imp__XamShowWordRegisterUI
__imp__XamShowWordRegisterUI:
 jmp *rex_ptr+3176(%rip)
.globl __imp__XamTaskSchedule
__imp__XamTaskSchedule:
 jmp *rex_ptr+3184(%rip)
.globl __imp__XamUserAreUsersFriends
__imp__XamUserAreUsersFriends:
 jmp *rex_ptr+3192(%rip)
.globl __imp__XamUserCheckPrivilege
__imp__XamUserCheckPrivilege:
 jmp *rex_ptr+3200(%rip)
.globl __imp__XamUserCreateAchievementEnumerator
__imp__XamUserCreateAchievementEnumerator:
 jmp *rex_ptr+3208(%rip)
.globl __imp__XamUserCreateStatsEnumerator
__imp__XamUserCreateStatsEnumerator:
 jmp *rex_ptr+3216(%rip)
.globl __imp__XamUserGetDeviceContext
__imp__XamUserGetDeviceContext:
 jmp *rex_ptr+3224(%rip)
.globl __imp__XamUserGetIndexFromXUID
__imp__XamUserGetIndexFromXUID:
 jmp *rex_ptr+3232(%rip)
.globl __imp__XamUserGetMembershipTierFromXUID
__imp__XamUserGetMembershipTierFromXUID:
 jmp *rex_ptr+3240(%rip)
.globl __imp__XamUserGetName
__imp__XamUserGetName:
 jmp *rex_ptr+3248(%rip)
.globl __imp__XamUserGetOnlineCountryFromXUID
__imp__XamUserGetOnlineCountryFromXUID:
 jmp *rex_ptr+3256(%rip)
.globl __imp__XamUserGetSigninInfo
__imp__XamUserGetSigninInfo:
 jmp *rex_ptr+3264(%rip)
.globl __imp__XamUserGetSigninState
__imp__XamUserGetSigninState:
 jmp *rex_ptr+3272(%rip)
.globl __imp__XamUserGetXUID
__imp__XamUserGetXUID:
 jmp *rex_ptr+3280(%rip)
.globl __imp__XamUserNuiEnableBiometric
__imp__XamUserNuiEnableBiometric:
 jmp *rex_ptr+3288(%rip)
.globl __imp__XamUserNuiGetEnrollmentIndex
__imp__XamUserNuiGetEnrollmentIndex:
 jmp *rex_ptr+3296(%rip)
.globl __imp__XamUserNuiGetUserIndex
__imp__XamUserNuiGetUserIndex:
 jmp *rex_ptr+3304(%rip)
.globl __imp__XamUserReadProfileSettings
__imp__XamUserReadProfileSettings:
 jmp *rex_ptr+3312(%rip)
.globl __imp__XamUserWriteProfileSettings
__imp__XamUserWriteProfileSettings:
 jmp *rex_ptr+3320(%rip)
.globl __imp__XamVoiceClose
__imp__XamVoiceClose:
 jmp *rex_ptr+3328(%rip)
.globl __imp__XamVoiceCreate
__imp__XamVoiceCreate:
 jmp *rex_ptr+3336(%rip)
.globl __imp__XamVoiceHeadsetPresent
__imp__XamVoiceHeadsetPresent:
 jmp *rex_ptr+3344(%rip)
.globl __imp__XamVoiceIsActiveProcess
__imp__XamVoiceIsActiveProcess:
 jmp *rex_ptr+3352(%rip)
.globl __imp__XamVoiceSubmitPacket
__imp__XamVoiceSubmitPacket:
 jmp *rex_ptr+3360(%rip)
.globl __imp__XamWriteBiometricData
__imp__XamWriteBiometricData:
 jmp *rex_ptr+3368(%rip)
.globl __imp__XamWriteGamerTile
__imp__XamWriteGamerTile:
 jmp *rex_ptr+3376(%rip)
.globl __imp__XamXStudioRequest
__imp__XamXStudioRequest:
 jmp *rex_ptr+3384(%rip)
.globl __imp__XamXlfsInitializeUploadQueue
__imp__XamXlfsInitializeUploadQueue:
 jmp *rex_ptr+3392(%rip)
.globl __imp__XamXlfsMountUploadQueueInstance
__imp__XamXlfsMountUploadQueueInstance:
 jmp *rex_ptr+3400(%rip)
.globl __imp__XamXlfsUninitializeUploadQueue
__imp__XamXlfsUninitializeUploadQueue:
 jmp *rex_ptr+3408(%rip)
.globl __imp__XamXlfsUnmountUploadQueueInstance
__imp__XamXlfsUnmountUploadQueueInstance:
 jmp *rex_ptr+3416(%rip)
.globl __imp__XampXAuthGetTitleBuffer
__imp__XampXAuthGetTitleBuffer:
 jmp *rex_ptr+3424(%rip)
.globl __imp__XampXAuthShutdown
__imp__XampXAuthShutdown:
 jmp *rex_ptr+3432(%rip)
.globl __imp__XampXAuthStartup
__imp__XampXAuthStartup:
 jmp *rex_ptr+3440(%rip)
.globl __imp__XeCryptBnQwBeSigVerify
__imp__XeCryptBnQwBeSigVerify:
 jmp *rex_ptr+3448(%rip)
.globl __imp__XeCryptRandom
__imp__XeCryptRandom:
 jmp *rex_ptr+3456(%rip)
.globl __imp__XeCryptRotSumSha
__imp__XeCryptRotSumSha:
 jmp *rex_ptr+3464(%rip)
.globl __imp__XeCryptSha
__imp__XeCryptSha:
 jmp *rex_ptr+3472(%rip)
.globl __imp__XeCryptSha256Final
__imp__XeCryptSha256Final:
 jmp *rex_ptr+3480(%rip)
.globl __imp__XeCryptSha256Init
__imp__XeCryptSha256Init:
 jmp *rex_ptr+3488(%rip)
.globl __imp__XeCryptSha256Update
__imp__XeCryptSha256Update:
 jmp *rex_ptr+3496(%rip)
.globl __imp__XeCryptShaFinal
__imp__XeCryptShaFinal:
 jmp *rex_ptr+3504(%rip)
.globl __imp__XeCryptShaInit
__imp__XeCryptShaInit:
 jmp *rex_ptr+3512(%rip)
.globl __imp__XeCryptShaUpdate
__imp__XeCryptShaUpdate:
 jmp *rex_ptr+3520(%rip)
.globl __imp__XeKeysGetConsoleID
__imp__XeKeysGetConsoleID:
 jmp *rex_ptr+3528(%rip)
.globl __imp__XeKeysGetKey
__imp__XeKeysGetKey:
 jmp *rex_ptr+3536(%rip)
.globl __imp__XexCheckExecutablePrivilege
__imp__XexCheckExecutablePrivilege:
 jmp *rex_ptr+3544(%rip)
.globl __imp__XexGetModuleHandle
__imp__XexGetModuleHandle:
 jmp *rex_ptr+3552(%rip)
.globl __imp__XexGetModuleSection
__imp__XexGetModuleSection:
 jmp *rex_ptr+3560(%rip)
.globl __imp__XexGetProcedureAddress
__imp__XexGetProcedureAddress:
 jmp *rex_ptr+3568(%rip)
.globl __imp__XexLoadImage
__imp__XexLoadImage:
 jmp *rex_ptr+3576(%rip)
.globl __imp__XexUnloadImage
__imp__XexUnloadImage:
 jmp *rex_ptr+3584(%rip)
.globl __imp__XexUnloadImageAndExitThread
__imp__XexUnloadImageAndExitThread:
 jmp *rex_ptr+3592(%rip)
.globl __imp____C_specific_handler
__imp____C_specific_handler:
 jmp *rex_ptr+3600(%rip)
.globl __imp___snprintf
__imp___snprintf:
 jmp *rex_ptr+3608(%rip)
.globl __imp___snwprintf
__imp___snwprintf:
 jmp *rex_ptr+3616(%rip)
.globl __imp___vscwprintf
__imp___vscwprintf:
 jmp *rex_ptr+3624(%rip)
.globl __imp___vsnprintf
__imp___vsnprintf:
 jmp *rex_ptr+3632(%rip)
.globl __imp__sprintf
__imp__sprintf:
 jmp *rex_ptr+3640(%rip)
.globl __imp__swprintf
__imp__swprintf:
 jmp *rex_ptr+3648(%rip)
.globl __imp__vsprintf
__imp__vsprintf:
 jmp *rex_ptr+3656(%rip)
.globl __imp__vswprintf
__imp__vswprintf:
 jmp *rex_ptr+3664(%rip)
.globl __imp__NtCreateMutant
__imp__NtCreateMutant:
 jmp *rex_ptr+3672(%rip)
.globl __imp__NtReleaseMutant
__imp__NtReleaseMutant:
 jmp *rex_ptr+3680(%rip)
.globl __imp__XamGetLanguage
__imp__XamGetLanguage:
 jmp *rex_ptr+3688(%rip)
.globl __imp__XamGetLocaleEx
__imp__XamGetLocaleEx:
 jmp *rex_ptr+3696(%rip)
.section .rdata,"dr"
n0: .asciz "__imp__DbgBreakPoint"
n1: .asciz "__imp__DbgPrint"
n2: .asciz "__imp__EtxProducerLog"
n3: .asciz "__imp__EtxProducerRegister"
n4: .asciz "__imp__EtxProducerUnregister"
n5: .asciz "__imp__ExAllocatePool"
n6: .asciz "__imp__ExAllocatePoolTypeWithTag"
n7: .asciz "__imp__ExCreateThread"
n8: .asciz "__imp__ExFreePool"
n9: .asciz "__imp__ExGetXConfigSetting"
n10: .asciz "__imp__ExRegisterTitleTerminateNotification"
n11: .asciz "__imp__ExTerminateThread"
n12: .asciz "__imp__FscGetCacheElementCount"
n13: .asciz "__imp__FscSetCacheElementCount"
n14: .asciz "__imp__HalReturnToFirmware"
n15: .asciz "__imp__KeAcquireSpinLockAtRaisedIrql"
n16: .asciz "__imp__KeBugCheck"
n17: .asciz "__imp__KeBugCheckEx"
n18: .asciz "__imp__KeDelayExecutionThread"
n19: .asciz "__imp__KeEnableFpuExceptions"
n20: .asciz "__imp__KeEnterCriticalRegion"
n21: .asciz "__imp__KeGetCurrentProcessType"
n22: .asciz "__imp__KeInitializeDpc"
n23: .asciz "__imp__KeInitializeMutant"
n24: .asciz "__imp__KeInsertQueueDpc"
n25: .asciz "__imp__KeLeaveCriticalRegion"
n26: .asciz "__imp__KeLockL2"
n27: .asciz "__imp__KeQueryBasePriorityThread"
n28: .asciz "__imp__KeQueryPerformanceFrequency"
n29: .asciz "__imp__KeQuerySystemTime"
n30: .asciz "__imp__KeReleaseMutant"
n31: .asciz "__imp__KeReleaseSpinLockFromRaisedIrql"
n32: .asciz "__imp__KeResetEvent"
n33: .asciz "__imp__KeRestoreFloatingPointState"
n34: .asciz "__imp__KeResumeThread"
n35: .asciz "__imp__KeSaveFloatingPointState"
n36: .asciz "__imp__KeSetAffinityThread"
n37: .asciz "__imp__KeSetBasePriorityThread"
n38: .asciz "__imp__KeSetCurrentProcessType"
n39: .asciz "__imp__KeSetDisableBoostThread"
n40: .asciz "__imp__KeSetEvent"
n41: .asciz "__imp__KeTlsAlloc"
n42: .asciz "__imp__KeTlsFree"
n43: .asciz "__imp__KeTlsGetValue"
n44: .asciz "__imp__KeTlsSetValue"
n45: .asciz "__imp__KeUnlockL2"
n46: .asciz "__imp__KeWaitForMultipleObjects"
n47: .asciz "__imp__KeWaitForSingleObject"
n48: .asciz "__imp__KfAcquireSpinLock"
n49: .asciz "__imp__KfReleaseSpinLock"
n50: .asciz "__imp__KiApcNormalRoutineNop"
n51: .asciz "__imp__LDICreateDecompression"
n52: .asciz "__imp__LDIDecompress"
n53: .asciz "__imp__LDIDestroyDecompression"
n54: .asciz "__imp__LDIResetDecompression"
n55: .asciz "__imp__MmAllocatePhysicalMemoryEx"
n56: .asciz "__imp__MmFreePhysicalMemory"
n57: .asciz "__imp__MmGetPhysicalAddress"
n58: .asciz "__imp__MmMapIoSpace"
n59: .asciz "__imp__MmQueryAddressProtect"
n60: .asciz "__imp__MmQueryAllocationSize"
n61: .asciz "__imp__MmQueryStatistics"
n62: .asciz "__imp__MmSetAddressProtect"
n63: .asciz "__imp__NetDll_WSACancelOverlappedIO"
n64: .asciz "__imp__NetDll_WSACleanup"
n65: .asciz "__imp__NetDll_WSACloseEvent"
n66: .asciz "__imp__NetDll_WSACreateEvent"
n67: .asciz "__imp__NetDll_WSAEventSelect"
n68: .asciz "__imp__NetDll_WSAGetLastError"
n69: .asciz "__imp__NetDll_WSAGetOverlappedResult"
n70: .asciz "__imp__NetDll_WSARecv"
n71: .asciz "__imp__NetDll_WSARecvFrom"
n72: .asciz "__imp__NetDll_WSAResetEvent"
n73: .asciz "__imp__NetDll_WSASend"
n74: .asciz "__imp__NetDll_WSASendTo"
n75: .asciz "__imp__NetDll_WSASetEvent"
n76: .asciz "__imp__NetDll_WSASetLastError"
n77: .asciz "__imp__NetDll_WSAStartup"
n78: .asciz "__imp__NetDll_WSAWaitForMultipleEvents"
n79: .asciz "__imp__NetDll_XHttpCloseHandle"
n80: .asciz "__imp__NetDll_XHttpConnect"
n81: .asciz "__imp__NetDll_XHttpCrackUrl"
n82: .asciz "__imp__NetDll_XHttpCrackUrlW"
n83: .asciz "__imp__NetDll_XHttpCreateUrl"
n84: .asciz "__imp__NetDll_XHttpCreateUrlW"
n85: .asciz "__imp__NetDll_XHttpDoWork"
n86: .asciz "__imp__NetDll_XHttpOpen"
n87: .asciz "__imp__NetDll_XHttpOpenRequest"
n88: .asciz "__imp__NetDll_XHttpOpenRequestUsingMemory"
n89: .asciz "__imp__NetDll_XHttpQueryAuthSchemes"
n90: .asciz "__imp__NetDll_XHttpQueryHeaders"
n91: .asciz "__imp__NetDll_XHttpQueryOption"
n92: .asciz "__imp__NetDll_XHttpReadData"
n93: .asciz "__imp__NetDll_XHttpReceiveResponse"
n94: .asciz "__imp__NetDll_XHttpSendRequest"
n95: .asciz "__imp__NetDll_XHttpSetCredentials"
n96: .asciz "__imp__NetDll_XHttpSetOption"
n97: .asciz "__imp__NetDll_XHttpSetStatusCallback"
n98: .asciz "__imp__NetDll_XHttpShutdown"
n99: .asciz "__imp__NetDll_XHttpStartup"
n100: .asciz "__imp__NetDll_XHttpWriteData"
n101: .asciz "__imp__NetDll_XNetCleanup"
n102: .asciz "__imp__NetDll_XNetConnect"
n103: .asciz "__imp__NetDll_XNetCreateKey"
n104: .asciz "__imp__NetDll_XNetDnsLookup"
n105: .asciz "__imp__NetDll_XNetDnsRelease"
n106: .asciz "__imp__NetDll_XNetDnsReverseLookup"
n107: .asciz "__imp__NetDll_XNetDnsReverseRelease"
n108: .asciz "__imp__NetDll_XNetGetBroadcastVersionStatus"
n109: .asciz "__imp__NetDll_XNetGetConnectStatus"
n110: .asciz "__imp__NetDll_XNetGetDebugXnAddr"
n111: .asciz "__imp__NetDll_XNetGetEthernetLinkStatus"
n112: .asciz "__imp__NetDll_XNetGetOpt"
n113: .asciz "__imp__NetDll_XNetGetSystemLinkPort"
n114: .asciz "__imp__NetDll_XNetGetTitleXnAddr"
n115: .asciz "__imp__NetDll_XNetGetXnAddrPlatform"
n116: .asciz "__imp__NetDll_XNetInAddrToServer"
n117: .asciz "__imp__NetDll_XNetInAddrToString"
n118: .asciz "__imp__NetDll_XNetInAddrToXnAddr"
n119: .asciz "__imp__NetDll_XNetQosGetListenStats"
n120: .asciz "__imp__NetDll_XNetQosListen"
n121: .asciz "__imp__NetDll_XNetQosLookup"
n122: .asciz "__imp__NetDll_XNetQosRelease"
n123: .asciz "__imp__NetDll_XNetQosServiceLookup"
n124: .asciz "__imp__NetDll_XNetRandom"
n125: .asciz "__imp__NetDll_XNetRegisterKey"
n126: .asciz "__imp__NetDll_XNetReplaceKey"
n127: .asciz "__imp__NetDll_XNetServerToInAddr"
n128: .asciz "__imp__NetDll_XNetSetOpt"
n129: .asciz "__imp__NetDll_XNetSetSystemLinkPort"
n130: .asciz "__imp__NetDll_XNetStartup"
n131: .asciz "__imp__NetDll_XNetTsAddrToInAddr"
n132: .asciz "__imp__NetDll_XNetUnregisterInAddr"
n133: .asciz "__imp__NetDll_XNetUnregisterKey"
n134: .asciz "__imp__NetDll_XNetXnAddrToInAddr"
n135: .asciz "__imp__NetDll_XNetXnAddrToMachineId"
n136: .asciz "__imp__NetDll_XnpCapture"
n137: .asciz "__imp__NetDll_XnpConfig"
n138: .asciz "__imp__NetDll_XnpConfigUPnP"
n139: .asciz "__imp__NetDll_XnpEthernetInterceptRecv"
n140: .asciz "__imp__NetDll_XnpEthernetInterceptSetCallbacks"
n141: .asciz "__imp__NetDll_XnpEthernetInterceptXmit"
n142: .asciz "__imp__NetDll_XnpGetActiveSocketList"
n143: .asciz "__imp__NetDll_XnpGetConfigStatus"
n144: .asciz "__imp__NetDll_XnpGetVlanXboxName"
n145: .asciz "__imp__NetDll_XnpLoadConfigParams"
n146: .asciz "__imp__NetDll_XnpLoadMachineAccount"
n147: .asciz "__imp__NetDll_XnpLogonClearQEvent"
n148: .asciz "__imp__NetDll_XnpLogonGetQFlags"
n149: .asciz "__imp__NetDll_XnpLogonGetQVals"
n150: .asciz "__imp__NetDll_XnpLogonGetStatus"
n151: .asciz "__imp__NetDll_XnpLogonSetPState"
n152: .asciz "__imp__NetDll_XnpLogonSetQEvent"
n153: .asciz "__imp__NetDll_XnpLogonSetQFlags"
n154: .asciz "__imp__NetDll_XnpLogonSetQVals"
n155: .asciz "__imp__NetDll_XnpNoteSystemTime"
n156: .asciz "__imp__NetDll_XnpRegisterKeyForCallerType"
n157: .asciz "__imp__NetDll_XnpSaveConfigParams"
n158: .asciz "__imp__NetDll_XnpSaveMachineAccount"
n159: .asciz "__imp__NetDll_XnpSetVlanXboxName"
n160: .asciz "__imp__NetDll_XnpUnregisterKeyForCallerType"
n161: .asciz "__imp__NetDll___WSAFDIsSet"
n162: .asciz "__imp__NetDll_accept"
n163: .asciz "__imp__NetDll_bind"
n164: .asciz "__imp__NetDll_closesocket"
n165: .asciz "__imp__NetDll_connect"
n166: .asciz "__imp__NetDll_getpeername"
n167: .asciz "__imp__NetDll_getsockname"
n168: .asciz "__imp__NetDll_getsockopt"
n169: .asciz "__imp__NetDll_inet_addr"
n170: .asciz "__imp__NetDll_ioctlsocket"
n171: .asciz "__imp__NetDll_listen"
n172: .asciz "__imp__NetDll_recv"
n173: .asciz "__imp__NetDll_recvfrom"
n174: .asciz "__imp__NetDll_select"
n175: .asciz "__imp__NetDll_send"
n176: .asciz "__imp__NetDll_sendto"
n177: .asciz "__imp__NetDll_setsockopt"
n178: .asciz "__imp__NetDll_shutdown"
n179: .asciz "__imp__NetDll_socket"
n180: .asciz "__imp__NtAllocateVirtualMemory"
n181: .asciz "__imp__NtCancelTimer"
n182: .asciz "__imp__NtClearEvent"
n183: .asciz "__imp__NtClose"
n184: .asciz "__imp__NtCreateEvent"
n185: .asciz "__imp__NtCreateFile"
n186: .asciz "__imp__NtCreateSemaphore"
n187: .asciz "__imp__NtCreateTimer"
n188: .asciz "__imp__NtDeviceIoControlFile"
n189: .asciz "__imp__NtDuplicateObject"
n190: .asciz "__imp__NtFlushBuffersFile"
n191: .asciz "__imp__NtFreeVirtualMemory"
n192: .asciz "__imp__NtOpenFile"
n193: .asciz "__imp__NtProtectVirtualMemory"
n194: .asciz "__imp__NtPulseEvent"
n195: .asciz "__imp__NtQueryDirectoryFile"
n196: .asciz "__imp__NtQueryFullAttributesFile"
n197: .asciz "__imp__NtQueryInformationFile"
n198: .asciz "__imp__NtQueryVirtualMemory"
n199: .asciz "__imp__NtQueryVolumeInformationFile"
n200: .asciz "__imp__NtQueueApcThread"
n201: .asciz "__imp__NtReadFile"
n202: .asciz "__imp__NtReadFileScatter"
n203: .asciz "__imp__NtReleaseSemaphore"
n204: .asciz "__imp__NtResumeThread"
n205: .asciz "__imp__NtSetEvent"
n206: .asciz "__imp__NtSetInformationFile"
n207: .asciz "__imp__NtSetTimerEx"
n208: .asciz "__imp__NtSignalAndWaitForSingleObjectEx"
n209: .asciz "__imp__NtSuspendThread"
n210: .asciz "__imp__NtWaitForMultipleObjectsEx"
n211: .asciz "__imp__NtWaitForSingleObjectEx"
n212: .asciz "__imp__NtWriteFile"
n213: .asciz "__imp__NtWriteFileGather"
n214: .asciz "__imp__NtYieldExecution"
n215: .asciz "__imp__ObCreateObject"
n216: .asciz "__imp__ObCreateSymbolicLink"
n217: .asciz "__imp__ObDeleteSymbolicLink"
n218: .asciz "__imp__ObDereferenceObject"
n219: .asciz "__imp__ObLookupThreadByThreadId"
n220: .asciz "__imp__ObOpenObjectByName"
n221: .asciz "__imp__ObOpenObjectByPointer"
n222: .asciz "__imp__ObReferenceObjectByHandle"
n223: .asciz "__imp__PsCamDeviceRequest"
n224: .asciz "__imp__RtlCaptureContext"
n225: .asciz "__imp__RtlCompareMemory"
n226: .asciz "__imp__RtlCompareMemoryUlong"
n227: .asciz "__imp__RtlEnterCriticalSection"
n228: .asciz "__imp__RtlFillMemoryUlong"
n229: .asciz "__imp__RtlFreeAnsiString"
n230: .asciz "__imp__RtlImageXexHeaderField"
n231: .asciz "__imp__RtlInitAnsiString"
n232: .asciz "__imp__RtlInitUnicodeString"
n233: .asciz "__imp__RtlInitializeCriticalSection"
n234: .asciz "__imp__RtlInitializeCriticalSectionAndSpinCount"
n235: .asciz "__imp__RtlLeaveCriticalSection"
n236: .asciz "__imp__RtlMultiByteToUnicodeN"
n237: .asciz "__imp__RtlNtStatusToDosError"
n238: .asciz "__imp__RtlRaiseException"
n239: .asciz "__imp__RtlTimeFieldsToTime"
n240: .asciz "__imp__RtlTimeToTimeFields"
n241: .asciz "__imp__RtlTryEnterCriticalSection"
n242: .asciz "__imp__RtlUnicodeStringToAnsiString"
n243: .asciz "__imp__RtlUnicodeToMultiByteN"
n244: .asciz "__imp__RtlUnwind"
n245: .asciz "__imp__VdCallGraphicsNotificationRoutines"
n246: .asciz "__imp__VdEnableDisableClockGating"
n247: .asciz "__imp__VdEnableRingBufferRPtrWriteBack"
n248: .asciz "__imp__VdGetCurrentDisplayGamma"
n249: .asciz "__imp__VdGetCurrentDisplayInformation"
n250: .asciz "__imp__VdGetSystemCommandBuffer"
n251: .asciz "__imp__VdInitializeEngines"
n252: .asciz "__imp__VdInitializeRingBuffer"
n253: .asciz "__imp__VdInitializeScalerCommandBuffer"
n254: .asciz "__imp__VdIsHSIOTrainingSucceeded"
n255: .asciz "__imp__VdPersistDisplay"
n256: .asciz "__imp__VdQuerySystemCommandBuffer"
n257: .asciz "__imp__VdQueryVideoFlags"
n258: .asciz "__imp__VdQueryVideoMode"
n259: .asciz "__imp__VdRetrainEDRAM"
n260: .asciz "__imp__VdRetrainEDRAMWorker"
n261: .asciz "__imp__VdSetDisplayMode"
n262: .asciz "__imp__VdSetDisplayModeOverride"
n263: .asciz "__imp__VdSetGraphicsInterruptCallback"
n264: .asciz "__imp__VdSetSystemCommandBuffer"
n265: .asciz "__imp__VdSetSystemCommandBufferGpuIdentifierAddress"
n266: .asciz "__imp__VdShutdownEngines"
n267: .asciz "__imp__VdSwap"
n268: .asciz "__imp__XAudioEnableDucker"
n269: .asciz "__imp__XAudioGetDuckerAttackTime"
n270: .asciz "__imp__XAudioGetDuckerHoldTime"
n271: .asciz "__imp__XAudioGetDuckerLevel"
n272: .asciz "__imp__XAudioGetDuckerReleaseTime"
n273: .asciz "__imp__XAudioGetDuckerThreshold"
n274: .asciz "__imp__XAudioGetSpeakerConfig"
n275: .asciz "__imp__XAudioGetVoiceCategoryVolume"
n276: .asciz "__imp__XAudioRegisterRenderDriverClient"
n277: .asciz "__imp__XAudioSubmitRenderDriverFrame"
n278: .asciz "__imp__XAudioUnregisterRenderDriverClient"
n279: .asciz "__imp__XGetAVPack"
n280: .asciz "__imp__XGetGameRegion"
n281: .asciz "__imp__XGetLanguage"
n282: .asciz "__imp__XGetVideoCapabilities"
n283: .asciz "__imp__XGetVideoMode"
n284: .asciz "__imp__XMACreateContext"
n285: .asciz "__imp__XMAReleaseContext"
n286: .asciz "__imp__XMsgCancelIORequest"
n287: .asciz "__imp__XMsgCompleteIORequest"
n288: .asciz "__imp__XMsgInProcessCall"
n289: .asciz "__imp__XMsgStartIORequest"
n290: .asciz "__imp__XMsgSystemProcessCall"
n291: .asciz "__imp__XNetLogonGetMachineID"
n292: .asciz "__imp__XNetLogonGetTitleID"
n293: .asciz "__imp__XNotifyGetNext"
n294: .asciz "__imp__XNotifyPositionUI"
n295: .asciz "__imp__XamAlloc"
n296: .asciz "__imp__XamAllocEx"
n297: .asciz "__imp__XamAvatarGenerateMipMaps"
n298: .asciz "__imp__XamAvatarGetAssets"
n299: .asciz "__imp__XamAvatarGetAssetsResultSize"
n300: .asciz "__imp__XamAvatarGetManifestLocalUser"
n301: .asciz "__imp__XamAvatarGetManifestsByXuid"
n302: .asciz "__imp__XamAvatarGetMetadataRandom"
n303: .asciz "__imp__XamAvatarGetMetadataSignedOutProfile"
n304: .asciz "__imp__XamAvatarGetMetadataSignedOutProfileCount"
n305: .asciz "__imp__XamAvatarInitialize"
n306: .asciz "__imp__XamAvatarLoadAnimation"
n307: .asciz "__imp__XamAvatarManifestGetBodyType"
n308: .asciz "__imp__XamAvatarSetCustomAsset"
n309: .asciz "__imp__XamAvatarShutdown"
n310: .asciz "__imp__XamBackgroundDownloadGetMode"
n311: .asciz "__imp__XamBackgroundDownloadSetMode"
n312: .asciz "__imp__XamCacheCloseFile"
n313: .asciz "__imp__XamCacheOpenFile"
n314: .asciz "__imp__XamCacheReset"
n315: .asciz "__imp__XamContentClose"
n316: .asciz "__imp__XamContentCreateDeviceEnumerator"
n317: .asciz "__imp__XamContentCreateEnumerator"
n318: .asciz "__imp__XamContentCreateEx"
n319: .asciz "__imp__XamContentDelete"
n320: .asciz "__imp__XamContentFlush"
n321: .asciz "__imp__XamContentGetCreator"
n322: .asciz "__imp__XamContentGetDeviceData"
n323: .asciz "__imp__XamContentGetDeviceName"
n324: .asciz "__imp__XamContentGetDeviceState"
n325: .asciz "__imp__XamContentGetLicenseMask"
n326: .asciz "__imp__XamContentGetThumbnail"
n327: .asciz "__imp__XamContentInstall"
n328: .asciz "__imp__XamContentLaunchImage"
n329: .asciz "__imp__XamContentOpenFile"
n330: .asciz "__imp__XamContentResolve"
n331: .asciz "__imp__XamContentSetThumbnail"
n332: .asciz "__imp__XamCreateEnumeratorHandle"
n333: .asciz "__imp__XamEnumerate"
n334: .asciz "__imp__XamFree"
n335: .asciz "__imp__XamFreeToken"
n336: .asciz "__imp__XamGetActiveDashAppInfo"
n337: .asciz "__imp__XamGetAppliesTo"
n338: .asciz "__imp__XamGetCurrentTitleId"
n339: .asciz "__imp__XamGetExecutionId"
n340: .asciz "__imp__XamGetOverlappedResult"
n341: .asciz "__imp__XamGetPrivateEnumStructureFromHandle"
n342: .asciz "__imp__XamGetSystemVersion"
n343: .asciz "__imp__XamGetToken"
n344: .asciz "__imp__XamInputGetCapabilities"
n345: .asciz "__imp__XamInputGetKeystrokeEx"
n346: .asciz "__imp__XamInputGetState"
n347: .asciz "__imp__XamInputSetState"
n348: .asciz "__imp__XamIsUIActive"
n349: .asciz "__imp__XamLoaderGetLaunchData"
n350: .asciz "__imp__XamLoaderGetLaunchDataSize"
n351: .asciz "__imp__XamLoaderLaunchTitle"
n352: .asciz "__imp__XamLoaderSetLaunchData"
n353: .asciz "__imp__XamLoaderTerminateTitle"
n354: .asciz "__imp__XamNotifyCreateListener"
n355: .asciz "__imp__XamNuiCameraElevationGetAngle"
n356: .asciz "__imp__XamNuiCameraElevationSetAngle"
n357: .asciz "__imp__XamNuiCameraElevationStopMovement"
n358: .asciz "__imp__XamNuiCameraRememberFloor"
n359: .asciz "__imp__XamNuiCameraTiltGetStatus"
n360: .asciz "__imp__XamNuiCameraTiltReportStatus"
n361: .asciz "__imp__XamNuiCameraTiltSetCallback"
n362: .asciz "__imp__XamNuiGetDeviceStatus"
n363: .asciz "__imp__XamNuiIdentityGetSessionId"
n364: .asciz "__imp__XamParseGamerTileKey"
n365: .asciz "__imp__XamProfileCreateEnumerator"
n366: .asciz "__imp__XamProfileEnumerate"
n367: .asciz "__imp__XamQueryLiveHiveA"
n368: .asciz "__imp__XamReadBiometricData"
n369: .asciz "__imp__XamReadString"
n370: .asciz "__imp__XamReadTileToTexture"
n371: .asciz "__imp__XamSessionCreateHandle"
n372: .asciz "__imp__XamSessionRefObjByHandle"
n373: .asciz "__imp__XamShowAchievementsUI"
n374: .asciz "__imp__XamShowCustomMessageComposeUI"
n375: .asciz "__imp__XamShowCustomPlayerListUI"
n376: .asciz "__imp__XamShowDeviceSelectorUI"
n377: .asciz "__imp__XamShowDirtyDiscErrorUI"
n378: .asciz "__imp__XamShowFriendRequestUI"
n379: .asciz "__imp__XamShowFriendsUI"
n380: .asciz "__imp__XamShowGameInviteUI"
n381: .asciz "__imp__XamShowGameVoiceChannelUI"
n382: .asciz "__imp__XamShowGamerCardUIForXUID"
n383: .asciz "__imp__XamShowGoldUpgradeUI"
n384: .asciz "__imp__XamShowKeyboardUI"
n385: .asciz "__imp__XamShowMarketplaceDownloadItemsUI"
n386: .asciz "__imp__XamShowMarketplaceUI"
n387: .asciz "__imp__XamShowMessageBoxUI"
n388: .asciz "__imp__XamShowMessageBoxUIEx"
n389: .asciz "__imp__XamShowMessageComposeUI"
n390: .asciz "__imp__XamShowMessagesUI"
n391: .asciz "__imp__XamShowPlayerReviewUI"
n392: .asciz "__imp__XamShowPlayersUI"
n393: .asciz "__imp__XamShowQuickChatUI"
n394: .asciz "__imp__XamShowSigninUI"
n395: .asciz "__imp__XamShowSigninUIp"
n396: .asciz "__imp__XamShowVoiceMailUI"
n397: .asciz "__imp__XamShowWordRegisterUI"
n398: .asciz "__imp__XamTaskSchedule"
n399: .asciz "__imp__XamUserAreUsersFriends"
n400: .asciz "__imp__XamUserCheckPrivilege"
n401: .asciz "__imp__XamUserCreateAchievementEnumerator"
n402: .asciz "__imp__XamUserCreateStatsEnumerator"
n403: .asciz "__imp__XamUserGetDeviceContext"
n404: .asciz "__imp__XamUserGetIndexFromXUID"
n405: .asciz "__imp__XamUserGetMembershipTierFromXUID"
n406: .asciz "__imp__XamUserGetName"
n407: .asciz "__imp__XamUserGetOnlineCountryFromXUID"
n408: .asciz "__imp__XamUserGetSigninInfo"
n409: .asciz "__imp__XamUserGetSigninState"
n410: .asciz "__imp__XamUserGetXUID"
n411: .asciz "__imp__XamUserNuiEnableBiometric"
n412: .asciz "__imp__XamUserNuiGetEnrollmentIndex"
n413: .asciz "__imp__XamUserNuiGetUserIndex"
n414: .asciz "__imp__XamUserReadProfileSettings"
n415: .asciz "__imp__XamUserWriteProfileSettings"
n416: .asciz "__imp__XamVoiceClose"
n417: .asciz "__imp__XamVoiceCreate"
n418: .asciz "__imp__XamVoiceHeadsetPresent"
n419: .asciz "__imp__XamVoiceIsActiveProcess"
n420: .asciz "__imp__XamVoiceSubmitPacket"
n421: .asciz "__imp__XamWriteBiometricData"
n422: .asciz "__imp__XamWriteGamerTile"
n423: .asciz "__imp__XamXStudioRequest"
n424: .asciz "__imp__XamXlfsInitializeUploadQueue"
n425: .asciz "__imp__XamXlfsMountUploadQueueInstance"
n426: .asciz "__imp__XamXlfsUninitializeUploadQueue"
n427: .asciz "__imp__XamXlfsUnmountUploadQueueInstance"
n428: .asciz "__imp__XampXAuthGetTitleBuffer"
n429: .asciz "__imp__XampXAuthShutdown"
n430: .asciz "__imp__XampXAuthStartup"
n431: .asciz "__imp__XeCryptBnQwBeSigVerify"
n432: .asciz "__imp__XeCryptRandom"
n433: .asciz "__imp__XeCryptRotSumSha"
n434: .asciz "__imp__XeCryptSha"
n435: .asciz "__imp__XeCryptSha256Final"
n436: .asciz "__imp__XeCryptSha256Init"
n437: .asciz "__imp__XeCryptSha256Update"
n438: .asciz "__imp__XeCryptShaFinal"
n439: .asciz "__imp__XeCryptShaInit"
n440: .asciz "__imp__XeCryptShaUpdate"
n441: .asciz "__imp__XeKeysGetConsoleID"
n442: .asciz "__imp__XeKeysGetKey"
n443: .asciz "__imp__XexCheckExecutablePrivilege"
n444: .asciz "__imp__XexGetModuleHandle"
n445: .asciz "__imp__XexGetModuleSection"
n446: .asciz "__imp__XexGetProcedureAddress"
n447: .asciz "__imp__XexLoadImage"
n448: .asciz "__imp__XexUnloadImage"
n449: .asciz "__imp__XexUnloadImageAndExitThread"
n450: .asciz "__imp____C_specific_handler"
n451: .asciz "__imp___snprintf"
n452: .asciz "__imp___snwprintf"
n453: .asciz "__imp___vscwprintf"
n454: .asciz "__imp___vsnprintf"
n455: .asciz "__imp__sprintf"
n456: .asciz "__imp__swprintf"
n457: .asciz "__imp__vsprintf"
n458: .asciz "__imp__vswprintf"
n459: .asciz "__imp__NtCreateMutant"
n460: .asciz "__imp__NtReleaseMutant"
n461: .asciz "__imp__XamGetLanguage"
n462: .asciz "__imp__XamGetLocaleEx"
.balign 8
.globl rex_noms
rex_noms:
 .quad n0
 .quad n1
 .quad n2
 .quad n3
 .quad n4
 .quad n5
 .quad n6
 .quad n7
 .quad n8
 .quad n9
 .quad n10
 .quad n11
 .quad n12
 .quad n13
 .quad n14
 .quad n15
 .quad n16
 .quad n17
 .quad n18
 .quad n19
 .quad n20
 .quad n21
 .quad n22
 .quad n23
 .quad n24
 .quad n25
 .quad n26
 .quad n27
 .quad n28
 .quad n29
 .quad n30
 .quad n31
 .quad n32
 .quad n33
 .quad n34
 .quad n35
 .quad n36
 .quad n37
 .quad n38
 .quad n39
 .quad n40
 .quad n41
 .quad n42
 .quad n43
 .quad n44
 .quad n45
 .quad n46
 .quad n47
 .quad n48
 .quad n49
 .quad n50
 .quad n51
 .quad n52
 .quad n53
 .quad n54
 .quad n55
 .quad n56
 .quad n57
 .quad n58
 .quad n59
 .quad n60
 .quad n61
 .quad n62
 .quad n63
 .quad n64
 .quad n65
 .quad n66
 .quad n67
 .quad n68
 .quad n69
 .quad n70
 .quad n71
 .quad n72
 .quad n73
 .quad n74
 .quad n75
 .quad n76
 .quad n77
 .quad n78
 .quad n79
 .quad n80
 .quad n81
 .quad n82
 .quad n83
 .quad n84
 .quad n85
 .quad n86
 .quad n87
 .quad n88
 .quad n89
 .quad n90
 .quad n91
 .quad n92
 .quad n93
 .quad n94
 .quad n95
 .quad n96
 .quad n97
 .quad n98
 .quad n99
 .quad n100
 .quad n101
 .quad n102
 .quad n103
 .quad n104
 .quad n105
 .quad n106
 .quad n107
 .quad n108
 .quad n109
 .quad n110
 .quad n111
 .quad n112
 .quad n113
 .quad n114
 .quad n115
 .quad n116
 .quad n117
 .quad n118
 .quad n119
 .quad n120
 .quad n121
 .quad n122
 .quad n123
 .quad n124
 .quad n125
 .quad n126
 .quad n127
 .quad n128
 .quad n129
 .quad n130
 .quad n131
 .quad n132
 .quad n133
 .quad n134
 .quad n135
 .quad n136
 .quad n137
 .quad n138
 .quad n139
 .quad n140
 .quad n141
 .quad n142
 .quad n143
 .quad n144
 .quad n145
 .quad n146
 .quad n147
 .quad n148
 .quad n149
 .quad n150
 .quad n151
 .quad n152
 .quad n153
 .quad n154
 .quad n155
 .quad n156
 .quad n157
 .quad n158
 .quad n159
 .quad n160
 .quad n161
 .quad n162
 .quad n163
 .quad n164
 .quad n165
 .quad n166
 .quad n167
 .quad n168
 .quad n169
 .quad n170
 .quad n171
 .quad n172
 .quad n173
 .quad n174
 .quad n175
 .quad n176
 .quad n177
 .quad n178
 .quad n179
 .quad n180
 .quad n181
 .quad n182
 .quad n183
 .quad n184
 .quad n185
 .quad n186
 .quad n187
 .quad n188
 .quad n189
 .quad n190
 .quad n191
 .quad n192
 .quad n193
 .quad n194
 .quad n195
 .quad n196
 .quad n197
 .quad n198
 .quad n199
 .quad n200
 .quad n201
 .quad n202
 .quad n203
 .quad n204
 .quad n205
 .quad n206
 .quad n207
 .quad n208
 .quad n209
 .quad n210
 .quad n211
 .quad n212
 .quad n213
 .quad n214
 .quad n215
 .quad n216
 .quad n217
 .quad n218
 .quad n219
 .quad n220
 .quad n221
 .quad n222
 .quad n223
 .quad n224
 .quad n225
 .quad n226
 .quad n227
 .quad n228
 .quad n229
 .quad n230
 .quad n231
 .quad n232
 .quad n233
 .quad n234
 .quad n235
 .quad n236
 .quad n237
 .quad n238
 .quad n239
 .quad n240
 .quad n241
 .quad n242
 .quad n243
 .quad n244
 .quad n245
 .quad n246
 .quad n247
 .quad n248
 .quad n249
 .quad n250
 .quad n251
 .quad n252
 .quad n253
 .quad n254
 .quad n255
 .quad n256
 .quad n257
 .quad n258
 .quad n259
 .quad n260
 .quad n261
 .quad n262
 .quad n263
 .quad n264
 .quad n265
 .quad n266
 .quad n267
 .quad n268
 .quad n269
 .quad n270
 .quad n271
 .quad n272
 .quad n273
 .quad n274
 .quad n275
 .quad n276
 .quad n277
 .quad n278
 .quad n279
 .quad n280
 .quad n281
 .quad n282
 .quad n283
 .quad n284
 .quad n285
 .quad n286
 .quad n287
 .quad n288
 .quad n289
 .quad n290
 .quad n291
 .quad n292
 .quad n293
 .quad n294
 .quad n295
 .quad n296
 .quad n297
 .quad n298
 .quad n299
 .quad n300
 .quad n301
 .quad n302
 .quad n303
 .quad n304
 .quad n305
 .quad n306
 .quad n307
 .quad n308
 .quad n309
 .quad n310
 .quad n311
 .quad n312
 .quad n313
 .quad n314
 .quad n315
 .quad n316
 .quad n317
 .quad n318
 .quad n319
 .quad n320
 .quad n321
 .quad n322
 .quad n323
 .quad n324
 .quad n325
 .quad n326
 .quad n327
 .quad n328
 .quad n329
 .quad n330
 .quad n331
 .quad n332
 .quad n333
 .quad n334
 .quad n335
 .quad n336
 .quad n337
 .quad n338
 .quad n339
 .quad n340
 .quad n341
 .quad n342
 .quad n343
 .quad n344
 .quad n345
 .quad n346
 .quad n347
 .quad n348
 .quad n349
 .quad n350
 .quad n351
 .quad n352
 .quad n353
 .quad n354
 .quad n355
 .quad n356
 .quad n357
 .quad n358
 .quad n359
 .quad n360
 .quad n361
 .quad n362
 .quad n363
 .quad n364
 .quad n365
 .quad n366
 .quad n367
 .quad n368
 .quad n369
 .quad n370
 .quad n371
 .quad n372
 .quad n373
 .quad n374
 .quad n375
 .quad n376
 .quad n377
 .quad n378
 .quad n379
 .quad n380
 .quad n381
 .quad n382
 .quad n383
 .quad n384
 .quad n385
 .quad n386
 .quad n387
 .quad n388
 .quad n389
 .quad n390
 .quad n391
 .quad n392
 .quad n393
 .quad n394
 .quad n395
 .quad n396
 .quad n397
 .quad n398
 .quad n399
 .quad n400
 .quad n401
 .quad n402
 .quad n403
 .quad n404
 .quad n405
 .quad n406
 .quad n407
 .quad n408
 .quad n409
 .quad n410
 .quad n411
 .quad n412
 .quad n413
 .quad n414
 .quad n415
 .quad n416
 .quad n417
 .quad n418
 .quad n419
 .quad n420
 .quad n421
 .quad n422
 .quad n423
 .quad n424
 .quad n425
 .quad n426
 .quad n427
 .quad n428
 .quad n429
 .quad n430
 .quad n431
 .quad n432
 .quad n433
 .quad n434
 .quad n435
 .quad n436
 .quad n437
 .quad n438
 .quad n439
 .quad n440
 .quad n441
 .quad n442
 .quad n443
 .quad n444
 .quad n445
 .quad n446
 .quad n447
 .quad n448
 .quad n449
 .quad n450
 .quad n451
 .quad n452
 .quad n453
 .quad n454
 .quad n455
 .quad n456
 .quad n457
 .quad n458
 .quad n459
 .quad n460
 .quad n461
 .quad n462
.globl rex_nb
rex_nb: .long 463
.data
.balign 8
.globl rex_ptr
rex_ptr: .space 3704
