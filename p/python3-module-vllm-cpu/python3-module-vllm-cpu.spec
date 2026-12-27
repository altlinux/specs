%define _unpackaged_files_terminate_build 1

Name: python3-module-vllm-cpu
Version: 0.26.0
Release: alt2
Summary: A high-throughput and memory-efficient inference engine for LLMs (CPU)
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/vllm/
Vcs: https://github.com/vllm-project/vllm

Source: %name-%version.tar
Source1: oneDNN-v3.10.tar.gz
Source2: ComputeLibrary-v52.6.0.tar.gz
Patch0: vllm-skip-optional-rust-frontend.patch

ExclusiveArch: x86_64 aarch64
# Disable python3 autoprovides to avoid duplicate Provides between CPU/CUDA variants.
AutoProv: nopython3
Conflicts: python3-module-vllm-cuda

# libtorch-cpu suppresses soname autoprovides; python3-module-torch-cpu pulls
# the required libraries, so drop the generated soname Requires.
%filter_from_requires /^libc10.*\.so/d
%filter_from_requires /^libtorch.*\.so/d
%filter_from_requires /^libshm\.so/d

# Suppress auto-generated python3(...) Requires (they include optional GPU-only
# and not-yet-packaged modules); runtime dependencies are listed explicitly.
%filter_from_requires /^python3(/d

# Runtime dependencies.
# Still missing in Sisyphus (upstream requirements/common.txt and cpu.txt):
# torchaudio, torchcodec, intel-openmp; ninja is provided by ninja-build.
Requires: python3-module-torch-cpu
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
Requires: python3-module-torchvision-cpu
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

BuildRequires(pre): rpm-build-pyproject
BuildRequires: gcc-c++
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: python3-dev
BuildRequires: libnuma-devel
BuildRequires: libprotobuf-devel
BuildRequires: protobuf-compiler
BuildRequires: libgomp-devel
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
BuildRequires: python3-module-setuptools_scm
BuildRequires: python3-module-setuptools_rust
BuildRequires: python3-module-packaging
BuildRequires: python3-module-jinja2
BuildRequires: python3-module-regex
BuildRequires: python3-module-torch-cpu
BuildRequires: python3-module-numpy
BuildRequires: python3-module-typing_extensions
BuildRequires: python3-module-requests
BuildRequires: python3-module-six

%description
vLLM is a high-throughput and memory-efficient inference and serving engine
for Large Language Models.

This package contains the CPU-only build.

%prep
%setup -a1
tar -xzf %{SOURCE2}
%autopatch -p1

%build
export VLLM_TARGET_DEVICE=cpu
export VLLM_VERSION_OVERRIDE=%version+cpu
export SETUPTOOLS_SCM_PRETEND_VERSION=%version+cpu
export FETCHCONTENT_SOURCE_DIR_ONEDNN=$PWD/oneDNN-3.10
export ACL_ROOT_DIR=$PWD/ComputeLibrary-52.6.0
# ALT keeps the libgomp.so development symlink in GCC's private directory.
gomp=$(gcc -print-file-name=libgomp.so 2>/dev/null || true)
if [ -e "$gomp" ]; then
    export CMAKE_ARGS="-DOPEN_MP=$gomp"
fi
export MAX_JOBS=%__nprocs
export CMAKE_BUILD_PARALLEL_LEVEL=%__nprocs
%pyproject_build

%install
%pyproject_install

%files
%doc README.md LICENSE
%_bindir/vllm
%python3_sitelibdir/vllm/
%python3_sitelibdir/vllm-*.dist-info/

%changelog
* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 0.26.0-alt2
- Drop duplicate python3(vllm) Provides conflicting with CUDA build.

* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 0.26.0-alt1
- Initial build for Sisyphus.
