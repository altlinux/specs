%define _unpackaged_files_terminate_build 1
%define pypi_name faster-whisper
%define mod_name faster_whisper

%def_with check

Name: python3-module-%pypi_name
Version: 1.2.1
Release: alt1

Summary: Whisper speech recognition with CTranslate2

License: MIT
Group: Development/Python3
URL: https://github.com/SYSTRAN/faster-whisper

# Source-url: https://github.com/SYSTRAN/faster-whisper/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
# https://github.com/SYSTRAN/faster-whisper/pull/1495
Patch1: faster-whisper-1.2.1-pyav-19.patch
# https://github.com/SYSTRAN/faster-whisper/pull/1389
Patch2: faster-whisper-1.2.1-huggingface-hub.patch

# pure Python, but not noarch: ctranslate2 is not available on i586
ExcludeArch: %ix86

# required upstream, but imported inside try: python3.req skips it
Requires: python3(onnxruntime)

BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
%if_with check
BuildRequires: python3-module-pytest
BuildRequires: python3-module-ctranslate2
BuildRequires: python3-module-av
BuildRequires: python3-module-huggingface-hub
BuildRequires: python3-module-numpy
BuildRequires: python3-module-onnxruntime
BuildRequires: python3-module-tokenizers
BuildRequires: python3-module-tqdm
%endif

%description
faster-whisper is a reimplementation of the OpenAI Whisper speech
recognition model on top of CTranslate2, a fast inference engine for
Transformer models. It is faster than openai/whisper and uses less memory
with the same accuracy, also with 8-bit quantization on the CPU.

The Whisper models are not included: they are downloaded from the Hugging
Face Hub on request or loaded from a local directory.

%prep
%setup
%autopatch -p1

%build
%pyproject_build

%install
%pyproject_install --platlib

%check
# the other tests download models
%pyproject_run_pytest -k available_models tests/test_utils.py
%pyproject_run -- python3 - <<'PY'
import numpy as np
from faster_whisper import decode_audio
from faster_whisper.vad import get_speech_timestamps

audio = decode_audio("tests/data/jfk.flac")
assert len(audio) == 11 * 16000, len(audio)
speech = get_speech_timestamps(audio)
assert speech and not get_speech_timestamps(np.zeros(32000, dtype="float32"))
PY

%files
%doc LICENSE README.md
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Sat Dec 26 2026 Vitaly Lipatov <lav@altlinux.ru> 1.2.1-alt1
- initial build for ALT Sisyphus

