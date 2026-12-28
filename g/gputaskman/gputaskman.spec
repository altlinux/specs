%define _unpackaged_files_terminate_build 1

%def_with check

Name: gputaskman
Version: 0.9.0
Release: alt1

Summary: An htop for what is inside your GPU, not just how full it is
License: MIT
Group: Monitoring
URL: https://github.com/shanselman/gputaskman

BuildRequires(pre): rpm-build-python3

BuildRequires: python3-devel
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
BuildRequires: python3-module-uv-build

%if_with check
BuildRequires: python3-module-nvidia-ml-py
BuildRequires: python3-module-psutil
BuildRequires: python3-module-textual
%endif

BuildArch: noarch

Source: %name-%version.tar

%description
A GPU task manager: per-process VRAM, GPU activity, and LLM model/KV-cache
insights for NVIDIA, AMD, and Intel GPUs (plus Huawei Ascend).

%prep
%setup
sed -i "s|docs/screenshots/||g" README.md

%build
%pyproject_build

%install
%pyproject_install

%check
#%%tox_create_default_config
%tox_check_pyproject

%files
%doc LICENSE README.md docs/screenshots/*.png
%python3_sitelibdir/%name/
%python3_sitelibdir/%{pyproject_distinfo %name}
%_bindir/gputaskman
%_bindir/gtm

%changelog
* Mon Dec 28 2026 Nikolay Strelkov <snk@altlinux.org> 0.9.0-alt1
- New version 0.9.0.

* Sun Dec 20 2026 Nikolay Strelkov <snk@altlinux.org> 0.8.0-alt1
- New version 0.8.0.

* Thu Dec 17 2026 Nikolay Strelkov <snk@altlinux.org> 0.7.0-alt1
- New version 0.7.0.

* Sun Dec 13 2026 Nikolay Strelkov <snk@altlinux.org> 0.6.1-alt1
- New version 0.6.1.

* Sat Dec 12 2026 Nikolay Strelkov <snk@altlinux.org> 0.6.0-alt1
- New version 0.6.0.

* Wed Dec 09 2026 Nikolay Strelkov <snk@altlinux.org> 0.5.2-alt1
- New version 0.5.2.

* Thu Dec 03 2026 Nikolay Strelkov <snk@altlinux.org> 0.5.0-alt1
- New version 0.5.0.

* Tue Dec 01 2026 Nikolay Strelkov <snk@altlinux.org> 0.4.6-alt1
- Initial build for Sisyphus
