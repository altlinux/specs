%define pypi_name keepachangelog

%def_with check

Name: python3-module-%pypi_name
Version: 2.0.0
Release: alt1

Summary: Convert keep a changelog markdown file into python dict

License: MIT
Group: Development/Python3
URL: https://pypi.org/project/keepachangelog
VCS: https://github.com/Colin-b/keepachangelog

Source: %name-%version.tar

BuildArch: noarch

BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools

%if_with check
BuildRequires: python3-module-flask-restx
BuildRequires: python3-module-httpx2
BuildRequires: python3-module-starlette
%endif

%description
%summary.

%prep
%setup

# fix license
sed -i 's/license = {file = "LICENSE"}/license-files = ["LICENSE"]/;
	/License :: OSI Approved :: MIT License/d' pyproject.toml

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%doc LICENSE *.md
%_bindir/%pypi_name
%python3_sitelibdir/%pypi_name
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sun Dec 06 2026 Alexander Kovalev <alexvk@altlinux.org> 2.0.0-alt1
- Initial build for ALT.
