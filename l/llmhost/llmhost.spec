%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

%def_with check

Name: llmhost
Version: 0.9.0beta
Release: alt1

Summary: run LLMs and image generation locally
License: AGPL-3.0-only
Group: Sciences/Computer science
Url: https://github.com/bkisonka/llmhost

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-cmake

BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: libstdc++-devel-static
BuildRequires: libatomic-devel-static

%if_with check
BuildRequires: ctest
%endif

ExcludeArch: %ix86

%description
llmhost is designed for running neural network models locally
on your machine under Linux: large language models (LLMs)
and image generation. Privacy and the ability to work in an
air-gapped environment are ensured. It is a wrapper around
llama.cpp and stable-diffusion.cpp that, by applying optimized,
automatically computed launch parameters, achieves the fullest
possible utilization of system resources and a significant
increase in inference speed.

%prep
%setup
sed -i "s|^systemctl --user daemon-reload|#systemctl --user daemon-reload|" scripts/install-systemd.sh

%build
%cmake \
       -DLLMHOST_STATIC=ON
%cmake_build

%install
install -Dpm755 %_cmake__builddir/llmhostd %buildroot%_bindir/llmhostd
install -Dpm755 %_cmake__builddir/lhctl    %buildroot%_bindir/lhctl

mkdir -p %buildroot%_datadir/bash-completion/completions/
%_cmake__builddir/lhctl completion bash > %buildroot%_datadir/bash-completion/completions/lhctl

export XDG_CONFIG_HOME=%buildroot/usr/lib
bash ./scripts/install-systemd.sh --no-start %buildroot%_bindir/llmhostd
sed -i "s|^ExecStart=.*|ExecStart=%_bindir/llmhostd|" %buildroot%_userunitdir/llmhostd.service

%check
%ctest -E "config|family_runtime|family"

%files
%doc README.md LICENSE docs
%_bindir/llmhostd
%_bindir/lhctl
%_userunitdir/llmhostd.service
%_datadir/bash-completion/completions/lhctl

%changelog
* Wed Dec 23 2026 Nikolay Strelkov <snk@altlinux.org> 0.9.0beta-alt1
- New version 0.9.0beta.

* Sat Dec 19 2026 Nikolay Strelkov <snk@altlinux.org> 0.8.0beta1-alt1
- New version 0.8.0beta1.

* Sat Dec 12 2026 Nikolay Strelkov <snk@altlinux.org> 0.7.0beta4-alt1
- New version 0.7.0beta4.

* Fri Dec 04 2026 Nikolay Strelkov <snk@altlinux.org> 0.7.0beta3-alt1
- New version 0.7.0beta3.

* Thu Dec 03 2026 Nikolay Strelkov <snk@altlinux.org> 0.7.0beta1-alt1
- Initial build for Sisyphus
