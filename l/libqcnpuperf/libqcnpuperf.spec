%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1
%define soname 1
%set_verify_elf_method strict
%def_disable static

Name: libqcnpuperf
Version: 1.0.1
Release: alt2
Summary: A Simple Lightweight NPU Metrics collection Library
License: BSD-3-Clause-Clear
Group: Development/C
Url: https://github.com/qualcomm/libqcnpuperf/
Vcs: https://github.com/qualcomm/libqcnpuperf/
Source: %name-%version.tar

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake libfastrpc-devel

# due fastrpc
ExclusiveArch: x86_64 aarch64

%description
%name is a lightweight libary providing apis to collect NPU Metrics.
This library can be easily integrated into a simple console application or a
profiling tools like NvTop or generate metrics for perfetto or integrate into
CI loops or any other applications. This library provides 3 simple apis.
qcom_dsp_init() qcom_dsp_get_prof_data() qcom_dsp_deinit()

%package -n lib%name%soname
Summary: A Simple Lightweight NPU Metrics collection Library
Group: System/Libraries

%description -n lib%name%soname
%name is a lightweight libary providing apis to collect NPU Metrics.
This library can be easily integrated into a simple console application or a
profiling tools like NvTop or generate metrics for perfetto or integrate into
CI loops or any other applications. This library provides 3 simple apis.
qcom_dsp_init() qcom_dsp_get_prof_data() qcom_dsp_deinit()

%package devel
Summary: Headers for library of %name
Group: Development/C

%description devel
Headers for library of %name

%if_enabled static
%package devel-static
Summary: Static library of %name
Group: Development/C
Requires: %name-devel = %EVR

%description devel-static
Static library of %name.
%endif

%prep
%setup

%build
%add_optflags -I%_includedir/linux-default/include
%cmake
%cmake_build

%install
%cmake_install

%files -n lib%name%soname
%doc README.md SECURITY.md LICENSE.txt
%_libdir/*.so.%{soname}*

%files devel
%_includedir/*.h
%_pkgconfigdir/*.pc
%_libdir/*.so

%if_enabled static
%files devel-static
%_libdir/*.a
%endif

%changelog
* Tue Dec 08 2026 L.A. Kostis <lakostis@altlinux.ru> 1.0.1-alt2
- Fix library package name.

* Mon Dec 07 2026 L.A. Kostis <lakostis@altlinux.ru> 1.0.1-alt1
- Initial build for ALTLinux.
