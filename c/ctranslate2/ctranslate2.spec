%define _unpackaged_files_terminate_build 1

%define abiversion 4
# commit of the third_party/ruy submodule in the release
%define ruy_commit 922de128296c181e812eba5a1038898e04b51253

# upstream builds: oneDNN on x86_64, OpenBLAS and ruy (int8) on aarch64
%ifarch x86_64
%def_with dnnl
%else
%def_without dnnl
%endif
%def_with check

Name: ctranslate2
Version: 4.9.5
Release: alt1

Summary: Fast inference engine for Transformer models

License: MIT AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND Zlib
Group: Sciences/Computer science
URL: https://github.com/OpenNMT/CTranslate2

# Source-url: https://github.com/OpenNMT/CTranslate2/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
# Source1-url: https://github.com/google/ruy/archive/%ruy_commit.tar.gz
Source1: %name-ruy-%version.tar
Patch: ctranslate2-4.9.5-system-libs.patch

ExcludeArch: %ix86

# only for ct2-eole-converter, eole is not packaged
%add_python3_req_skip eole.config.run eole.constants eole.inputters.inputter

BuildRequires(pre): rpm-macros-cmake
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-cmake
BuildRequires: rpm-build-python3
BuildRequires: gcc-c++
BuildRequires: libgomp-devel
BuildRequires: libspdlog-devel
BuildRequires: nlohmann-json-devel
BuildRequires: libhalf-devel
BuildRequires: cxxopts-devel
BuildRequires: libcpu_features-devel
%if_with dnnl
BuildRequires: libdnnl-devel
%else
BuildRequires: libopenblas-devel
BuildRequires: libcpuinfo-devel
%endif
BuildRequires: python3-devel
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
BuildRequires: python3-module-pybind11
%if_with check
BuildRequires: libgtest-devel
BuildRequires: python3-module-pytest
BuildRequires: python3-module-numpy
BuildRequires: python3-module-safetensors
BuildRequires: python3-module-yaml
%endif

%description
CTranslate2 is a C++ and Python library for efficient inference with
Transformer models (Whisper, Llama, NLLB, BERT and others). It implements
a custom runtime with weights quantization, layers fusion and batch
reordering. CPU kernels are selected at run time for the instruction set
of the machine.

This package contains the ct2-translator command line client.

%package -n lib%{name}_%abiversion
Summary: Shared library of CTranslate2
Group: System/Libraries

%description -n lib%{name}_%abiversion
Shared library of CTranslate2, an inference engine for Transformer models.

%package -n lib%name-devel
Summary: Development files for CTranslate2
Group: Development/C++
Requires: lib%{name}_%abiversion = %EVR

%description -n lib%name-devel
Header files and CMake configuration for CTranslate2, an inference engine
for Transformer models.

%package -n python3-module-%name
Summary: Python bindings for CTranslate2
Group: Development/Python3

%description -n python3-module-%name
Python bindings for CTranslate2, an inference engine for Transformer
models, and the converters of models to its format.

%prep
%setup -a1
%patch -p1

# use the system headers
rm -rv include/nlohmann include/half_float
subst 's|<half_float/half.hpp>|<half.hpp>|' include/ctranslate2/types.h

# no rpath to /usr/local and keep the debug information
subst '/-rpath,\/usr\/local\/lib64/d; /"-g0"/d; /--strip-debug/d' python/setup.py
cp -v README.md python/

%build
%cmake \
    -DCMAKE_BUILD_TYPE=Release \
    -DWITH_SYSTEM_LIBS=ON \
    -DWITH_MKL=OFF \
    -DOPENMP_RUNTIME=COMP \
    -DENABLE_CPU_DISPATCH=ON \
%if_with dnnl
    -DWITH_DNNL=ON \
%else
    -DWITH_OPENBLAS=ON \
    -DOPENBLAS_INCLUDE_DIR=%_includedir/openblas \
    -DWITH_RUY=ON \
%endif
%if_with check
    -DBUILD_TESTS=ON \
%endif
    %nil
%cmake_build

export CPATH=$PWD/include
export LIBRARY_PATH=$PWD/%_cmake__builddir
cd python
%pyproject_build

%install
%cmake_install
# need the CUDA headers
rm -rv %buildroot%_includedir/%name/ops/flash-attention
cd python
%pyproject_install

%check
export LD_LIBRARY_PATH=$PWD/%_cmake__builddir
%_cmake__builddir/tests/ctranslate2_test tests/data
cd python
# not from python/: the source tree would shadow the built module;
# the excluded tests need torch, wurlitzer and toolkits missing in ALT
%pyproject_run -- bash -s <<'END'
set -e
cd tests
python3 -m pytest \
    --ignore=test_eole.py \
    --ignore=test_fairseq.py \
    --ignore=test_opennmt_py.py \
    --ignore=test_opennmt_tf.py \
    --ignore=test_transformers.py \
    --ignore=test_drama3_model_conversion.py \
    --ignore=test_drama3_standard_conversion.py \
    --ignore=test_drama3_weights.py \
    -k 'not torch and not test_logging'
END

%files
%doc CHANGELOG.md README.md
%_bindir/ct2-translator

%files -n lib%{name}_%abiversion
%doc LICENSE
%_libdir/lib%name.so.%abiversion
%_libdir/lib%name.so.%abiversion.*

%files -n lib%name-devel
%_includedir/%name/
%_libdir/lib%name.so
%_cmakedir/%name/

%files -n python3-module-%name
%_bindir/ct2-*-converter
%python3_sitelibdir/%name/
%python3_sitelibdir/%{pyproject_distinfo %name}/

%changelog
* Sat Dec 26 2026 Vitaly Lipatov <lav@altlinux.ru> 4.9.5-alt1
- initial build for ALT Sisyphus

