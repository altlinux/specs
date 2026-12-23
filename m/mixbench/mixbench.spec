%define git e08a88b
%define _cmake %cmake -DCMAKE_BUILD_TYPE=RelWithDebInfo
%define hip_targets gfx906;gfx908;gfx90a;gfx942;gfx950;gfx1030;gfx1031;gfx1100;gfx1101;gfx1102;gfx1151;gfx1200;gfx1201;gfx1250
%define basic_targets cpu opencl

%ifarch x86_64 aarch64
%def_with cuda
%else
%def_without cuda
%endif
%ifarch x86_64
# rocm in sisyphus is too old
# update blocked by https://bugzilla.altlinux.org/56361
%def_without rocm
%def_with oneapi
%else
%def_without rocm
%def_without oneapi
%endif

%if_with cuda
%define cuda_target cuda
%endif
%if_with rocm
%define rocm_target hip
%endif
%if_with oneapi
%define oneapi_target sycl
%endif

Name: mixbench
Version: 0.04
Release: alt21.g%{git}
Summary: A GPU benchmark tool for evaluating GPUs and CPUs on mixed operational intensity kernels
License: GPL-2.0
Group: System/Configuration/Hardware
Url: https://github.com/ekondis/mixbench
Vcs: https://github.com/ekondis/mixbench

Source0: %name-%version.tar
Patch: %name-%version-%release.patch
Patch1: mixbench-opencl-alt-cl-dir.patch

BuildRequires(pre): cmake
BuildRequires: opencl-cpp-headers ocl-icd-devel gcc-c++ libgomp-devel
%if_with cuda
BuildRequires(pre): rpm-macros-cuda-toolkit
BuildRequires: %cuda_buildreq nvidia-cuda-devel-static
%endif
%if_with rocm
BuildRequires: llvm-rocm-devel hip-devel rocm-comgr-devel hsa-rocr-devel
%endif
%if_with oneapi
BuildRequires: libstdc++-devel libsycl-devel llvm-spirv llvm-dpcpp clang-dpcpp clang-dpcpp-tools clang-dpcpp-devel
%endif

%description
The purpose of this benchmark tool is to evaluate performance bounds of GPUs
(or CPUs) on mixed operational intensity kernels. The executed kernel is
customized on a range of different operational intensity values. Modern GPUs
are able to hide memory latency by switching execution to threads able to
perform compute operations. Using this tool one can assess the practical
optimum balance in both types of operations for a compute device. CUDA, HIP,
OpenCL and SYCL implementations have been developed, targeting GPUs, or OpenMP
when using a CPU as a target.

%package opencl
Summary: %name with OpenCL support
Group: System/Configuration/Hardware
Requires: opencl-filesystem

%description opencl
%name with OpenCL support.

%package cuda
Summary: %name with CUDA support
Group: System/Configuration/Hardware
Requires: libcuda

%description cuda
%name with CUDA support.

%package hip
Summary: %name with ROCm/HIP support
Group: System/Configuration/Hardware

%description hip
%name with ROCm/HIP support.

%package oneapi
Summary: %name with oneAPI/SYCL support
Group: System/Configuration/Hardware

%description oneapi
%name with oneAPI/SYCL support.

%prep
%setup
%autopatch -p1

%build
for target in %basic_targets; do
pushd %name-$target
%_cmake
%cmake_build
popd
done
%if_with cuda
pushd %name-%cuda_target
%_cmake %cuda_cmake_flags
%cmake_build
popd
%endif
%if_with rocm
pushd %name-%rocm_target
ALTWRAP_LLVM_VERSION=rocm \
%_cmake \
	-DCMAKE_C_COMPILER=clang \
	-DCMAKE_CXX_COMPILER=clang++ \
	-DCMAKE_EXE_LINKER_FLAGS='-fuse-ld=lld' \
	-DCMAKE_HIP_ARCHITECTURES="%hip_targets"
%cmake_build
popd
%endif
%if_with oneapi
pushd %name-%oneapi_target
# DPCPP is not compatible with LTO
%define optflags_lto %nil
%add_optflags -fsycl
%_cmake \
	-DCMAKE_C_COMPILER=%prefix/lib/llvm-dpcpp/bin/clang \
	-DCMAKE_CXX_COMPILER=%prefix/lib/llvm-dpcpp/bin/clang++
%cmake_build
%endif

%install
mkdir -p %buildroot{%_bindir,%_datadir/%name-opencl}
for target in %basic_targets %{?cuda_target:%cuda_target} %{?rocm_target:%rocm_target} %{?oneapi_target:%oneapi_target}; do
pushd %name-$target/%_cmake__builddir
[ -n "$target" -a "$target" == opencl ] && install -pm644 ../mix_kernels.cl %buildroot%_datadir/%name-opencl/
[ -n "$target" -a "$target" == opencl ] && target=ocl ||:
install -pm755 %name-$target %buildroot%_bindir/
popd
done

%files
%doc LICENSE README.md
%_bindir/%name-cpu

%files opencl
%doc %name-opencl/README.md
%_bindir/%name-ocl
%_datadir/%name-opencl

%if_with cuda
%files cuda
%doc %name-cuda/README.md
%_bindir/%name-cuda
%endif

%if_with rocm
%files hip
%doc %name-hip/README.md
%_bindir/%name-hip
%endif

%if_with oneapi
%files oneapi
%doc %name-sycl/README.md
%_bindir/%name-sycl
%endif

%changelog
* Tue Dec 22 2026 L.A. Kostis <lakostis@altlinux.ru> 0.04-alt21.ge08a88b
- Initial build for ALTLinux.

