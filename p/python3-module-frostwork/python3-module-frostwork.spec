%define pypi_name frostwork

#FileNotFoundError: [Errno 2] No such file or directory: 'git'
%def_disable check

%def_disable bootstrap

Name: python3-module-%pypi_name
Version: 0.2.2
Release: alt1

Summary: Fast HTML extraction for Python and Rust, without a DOM.
Group: Development/Python3
License: Apache-2.0
Url: https://pypi.python.org/pypi/%pypi_name

Vcs: https://github.com/scrapy/frostwork.git

Source: https://pypi.io/packages/source/f/%pypi_name/%pypi_name-%version.tar.gz
Source1: %pypi_name-%version-cargo.tar

BuildRequires(pre): rpm-build-python3 rpm-build-rust
BuildRequires: rust-cargo python3(wheel) python3(maturin)
%{?_enable_check:BuildRequires: python3(pytest) python3(lxml)
BuildRequires: python3(parsel) python3(web_poet)}

%description
%summary

%prep
%setup -n %pypi_name-%version %{?_disable_bootstrap:-a1}
%{?_enable_bootstrap:
mkdir .cargo
cargo vendor | sed 's/^directory = ".*"/directory = "vendor"/g' > .cargo/config.toml
tar -cf %_sourcedir/%pypi_name-%version-cargo.tar .cargo/ vendor/}

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest


%files
%_bindir/%pypi_name-audit
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}
%doc README*

%changelog
* Fri Nov 06 2026 Yuri N. Sedunov <aris@altlinux.org> 0.2.2-alt1
- first build for Sisyphus



