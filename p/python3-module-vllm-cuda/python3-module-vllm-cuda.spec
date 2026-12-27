%define _unpackaged_files_terminate_build 1

# Debug info for CUDA extensions is huge and requires libcuda debuginfo.
%global __find_debuginfo_files %nil

%def_with check
%def_with cuda
%set_gcc_version %cuda_gcc_version

Name: python3-module-vllm-cuda
Version: 0.26.0
Release: alt1
Summary: A high-throughput and memory-efficient inference engine for LLMs (CUDA)
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/vllm/
Vcs: https://github.com/vllm-project/vllm

Source: %name-%version.tar
# Vendored CMake FetchContent sources (offline build, exact upstream commits).
Source1: cutlass-v4.4.2.tar.gz
Source2: deepgemm.tar.gz
Source3: msa.tar.gz
Source4: flashmla.tar.gz
Source5: qutlass.tar.gz
Source6: tml-fa4.tar.gz
Source7: triton_kernels.tar.gz
Source8: flash-attention.tar.gz
Patch0: vllm-skip-optional-rust-frontend.patch
Patch1: vllm-cuda-python314-flash-attn.patch
Patch2: vllm-cuda-cutlass-cuda13-cccl.patch
Patch3: vllm-cuda-deepgemm-rpath.patch

ExclusiveArch: x86_64 aarch64
# Disable python3 autoprovides to avoid duplicate Provides between CPU/CUDA variants.
AutoProv: nopython3
Conflicts: python3-module-vllm-cpu

# libtorch-cuda suppresses soname autoprovides; python3-module-torch-cuda pulls
# the required libraries, so drop the generated soname Requires.
%filter_from_requires /^libc10.*\.so/d
%filter_from_requires /^libtorch.*\.so/d
%filter_from_requires /^libshm\.so/d
%filter_from_requires /\/torch\/lib\/libtorch_python\.so/d

# Suppress auto-generated python3(...) Requires (they include optional GPU-only
# and not-yet-packaged modules); runtime dependencies are listed explicitly.
%filter_from_requires /^python3(/d

# Runtime dependencies.
Requires: python3-module-torch-cuda
Requires: python3-module-transformers
Requires: python3-module-huggingface-hub
Requires: python3-module-tokenizers
Requires: python3-module-safetensors
Requires: python3-module-numpy
Requires: python3-module-regex
Requires: python3-module-cachetools
Requires: python3-module-psutil
Requires: python3-module-sentencepiece
Requires: python3-module-requests
Requires: python3-module-urllib3
Requires: python3-module-certifi
Requires: python3-module-tqdm
Requires: python3-module-py-cpuinfo2
Requires: python3-module-protobuf
Requires: python3-module-fastapi
Requires: python3-module-starlette
Requires: python3-module-aiohttp
Requires: python3-module-multidict
Requires: python3-module-openai
Requires: python3-module-pydantic
Requires: python3-module-prometheus_client
Requires: python3-module-pillow
Requires: python3-module-prometheus-fastapi-instrumentator
Requires: python3-module-tiktoken
Requires: python3-module-lark
Requires: python3-module-typing_extensions
Requires: python3-module-filelock
Requires: python3-module-jsonschema
Requires: python3-module-zmq
Requires: python3-module-msgspec
Requires: python3-module-opencv
Requires: python3-module-yaml
Requires: python3-module-six
Requires: python3-module-setuptools
Requires: python3-module-cloudpickle
Requires: python3-module-watchfiles
Requires: python3-module-python-json-logger
Requires: python3-module-cbor2
Requires: python3-module-ijson
Requires: python3-module-setproctitle
Requires: python3-module-anthropic
Requires: python3-module-mcp
Requires: python3-module-numba
Requires: python3-module-torchvision-cuda
Requires: python3-module-blake3
Requires: python3-module-compressed-tensors
Requires: python3-module-depyf
Requires: python3-module-einops
Requires: python3-module-llguidance
Requires: python3-module-lm-format-enforcer
Requires: python3-module-mistral-common
Requires: python3-module-model-hosting-container-standards
Requires: python3-module-openai-harmony
Requires: python3-module-opentelemetry-semantic-conventions-ai
Requires: python3-module-outlines-core
Requires: python3-module-partial-json-parser
Requires: python3-module-pybase64
Requires: python3-module-xgrammar

# Optional GPU runtime dependencies (upstream requirements/cuda.txt) are not
# hard Requires because vLLM has functional fallbacks when they are absent:
# already packaged in Sisyphus: nvtx, fastsafetensors.
# Still missing/not packageable in Sisyphus: torchaudio, torchcodec,
# PyNvVideoCodec (proprietary wheel-only), flashinfer-python/flashinfer-cubin,
# apache-tvm-ffi pin (0.1.16 present vs ==0.1.10), tilelang,
# nvidia-cutlass-dsl (wheel-only), quack-kernels, tokenspeed-mla,
# humming-kernels, triton (required for most GPU kernels at runtime).

BuildRequires(pre): rpm-build-pyproject rpm-macros-cuda-toolkit
%set_gcc_version %cuda_gcc_version
BuildRequires: %cuda_buildreq
BuildRequires: nvidia-cuda-devel-static
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: python3-dev
BuildRequires: libnuma-devel
BuildRequires: libprotobuf-devel
BuildRequires: protobuf-compiler
BuildRequires: libgomp-devel
BuildRequires: libcudnn-devel
BuildRequires: libnccl-devel
BuildRequires: cudnn-frontend-devel
BuildRequires: pybind11-devel
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
BuildRequires: python3-module-setuptools_scm
BuildRequires: python3-module-setuptools_rust
BuildRequires: python3-module-packaging
BuildRequires: python3-module-jinja2
BuildRequires: python3-module-regex
BuildRequires: python3-module-torch-cuda
BuildRequires: python3-module-numpy
BuildRequires: python3-module-typing_extensions
BuildRequires: python3-module-requests
BuildRequires: python3-module-six

%description
vLLM is a high-throughput and memory-efficient inference and serving engine
for Large Language Models.

This package contains the CUDA-enabled build.

%prep
%setup
tar -xzf %{SOURCE1}
tar -xzf %{SOURCE2}
tar -xzf %{SOURCE3}
tar -xzf %{SOURCE4}
tar -xzf %{SOURCE5}
tar -xzf %{SOURCE6}
tar -xzf %{SOURCE7}
tar -xzf %{SOURCE8}
%autopatch -p1

%build
export VLLM_TARGET_DEVICE=cuda
export VLLM_VERSION_OVERRIDE=%version+cuda
export SETUPTOOLS_SCM_PRETEND_VERSION=%version+cuda
export VLLM_CUTLASS_SRC_DIR=$PWD/cutlass-v4.4.2
export DEEPGEMM_SRC_DIR=$PWD/deepgemm
export FMHA_SM100_SRC_DIR=$PWD/msa
export FLASH_MLA_SRC_DIR=$PWD/flashmla
export QUTLASS_SRC_DIR=$PWD/qutlass
export TML_FA4_SRC_DIR=$PWD/tml-fa4
export TRITON_KERNELS_SRC_DIR=$PWD/triton_kernels
export VLLM_FLASH_ATTN_SRC_DIR=$PWD/flash-attention
export MAX_JOBS=%__nprocs
export CMAKE_BUILD_PARALLEL_LEVEL=%__nprocs
%if_with cuda
%cuda_export
%endif
%pyproject_build

%install
%pyproject_install
ln -s %{python3_sitelibdir}/torch/lib/libtorch_python.so \
    %{buildroot}%{python3_sitelibdir}/vllm/third_party/deep_gemm/libtorch_python.so

%files
%doc README.md LICENSE
%_bindir/vllm
%python3_sitelibdir/vllm/
%python3_sitelibdir/vllm-*.dist-info/

%changelog
* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 0.26.0-alt1
- Initial build for Sisyphus.
