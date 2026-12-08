%define soname 1
%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1
# tests are aarch64 only and broken:
# [aarch64] ldd: ERROR: ./usr/lib64/fastrpc_test/v68/libmultithreading_skel.so: failed to find the program interpreter
# program header entry 0: file size greater than memory size
# verify-elf: ERROR: ./usr/lib64/fastrpc_test/v68/libhap_example_skel.so: STACK entry not found
%def_without tests

Name: fastrpc
Version: 1.0.10
Release: alt1
Summary: FastRPC is Qualcomm's userspace library that facilitates efficient remote procedure calls between the CPU and DSP
License: BSD-3-Clause
Group: System/Libraries
Url: https://github.com/qualcomm/fastrpc
Source: %name-%version.tar

Patch: %name-alt-tests.patch

BuildRequires: libbsd-devel libyaml-devel

ExclusiveArch: x86_64 aarch64

%description
A Remote Procedure Call (RPC) allows a computer program calling a procedure to
execute in another remote processor, while hiding the details of the remote
interaction. FastRPC is the RPC mechanism used to enable remote function calls
between the CPU and DSP.

Customers with algorithms that benefit from being executed on the DSP can use
the FastRPC framework to offload large processing tasks onto the DSP. The DSP
can then leverage its internal processing resources, such as HVX, to execute
the tasks in a more compute- and power-efficient way than the CPU.

FastRPC interfaces are defined in an IDL file, and they are compiled using the
QAIC compiler to generate header files and stub and skel code. The header files
and stub should be built and linked into the CPU executable while the header
files and skel should be built and linked into the DSP library.

%package -n lib%name%soname
Summary: FastRPC interfaces library
Group: System/Libraries

%description -n lib%name%soname
FastRPC is Qualcomm's userspace library that facilitates efficient remote
procedure calls between the CPU and DSP for high-performance computing.

%package -n lib%name-devel
Summary: Development library for %name
Group: Development/C

%description -n lib%name-devel
This package contains the development library for %name.

%package tools
Summary: FastRPC DSP daemon and tools
Group: System/Kernel and hardware

%description tools
This package contains the FastRPC DSP daemon and tools for %name.

%package tests
Summary: FastRPC DSP vaidation tests
Group: System/Kernel and hardware

%description tests
This application provides test demostrator for %name to offload computations to
different DSP (Digital Signal Processor) domains.

%prep
%setup
%patch -p1

%build
%autoreconf
%configure \
	--enable-stricter\
	--with-sysusersdir=%_sysusersdir \
	--with-systemdsystemunitdir=%_unitdir \
	--with-udevrulesdir=%_udevrulesdir
%make_build

%install
%makeinstall_std
%if_without tests
rm -rf %buildroot%_libdir/fastrpc_test %buildroot%_bindir/{fastrpc_test,fastrpc-healthcheck} %buildroot%_man1dir/fastrpc-healthcheck.1*
%endif

%files -n lib%name%soname
%doc README.md LICENSE.txt
%_libdir/lib*.so.%{soname}*

%files -n lib%name-devel
%_includedir/%name
%_libdir/lib*.so
%_man3dir/%name.3*

%files tools
%_sbindir/*
%_unitdir/*
%_udevrulesdir/*.rules
%_sysusersdir/*
%_man8dir/*

%if_with tests
%files tests
%doc test/*.md
%_bindir/*
%_libdir/fastrpc_test
%_man1dir/fastrpc-healthcheck.1*
%endif

%changelog
* Mon Dec 07 2026 L.A. Kostis <lakostis@altlinux.ru> 1.0.10-alt1
- Initial build for ALTLinux.
- tests: disable for now.

