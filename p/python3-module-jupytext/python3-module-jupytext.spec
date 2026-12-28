%define pypi_name jupytext

%def_with check

Name:    python3-module-%pypi_name
Version: 1.19.8
Release: alt1

Summary: Jupyter Notebooks as Markdown Documents, Julia, Python or R scripts
License: MIT
Group:   Development/Python3
URL:     https://github.com/jupytext/jupytext

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: python3-module-hatchling

%if_with check
BuildRequires: python3-module-pytest
BuildRequires: python3-module-pytest-asyncio
BuildRequires: python3-module-jupyter_client
BuildRequires: python3-module-nbformat
BuildRequires: python3-module-yaml
BuildRequires: python3-module-jupyter_server
BuildRequires: python3-module-nbclient
BuildRequires: python3-module-black
BuildRequires: python3-module-GitPython
BuildRequires: python3-module-pre-commit
BuildRequires: python3-module-nbconvert
%endif

BuildArch: noarch

Source: %pypi_name-%version.tar

%description
%summary.

%prep
%setup -n %pypi_name-%version

%build
%pyproject_build

%install
%pyproject_install

# Move config files to proper location
install -d -m 755 %buildroot%_sysconfdir/jupyter/jupyter_notebook_config.d
install -d -m 755 %buildroot%_sysconfdir/jupyter/jupyter_server_config.d
mv %buildroot%_prefix%_sysconfdir/jupyter/jupyter_notebook_config.d/%pypi_name.json \
   %buildroot%_sysconfdir/jupyter/jupyter_notebook_config.d/
mv %buildroot%_prefix%_sysconfdir/jupyter/jupyter_server_config.d/%pypi_name.json \
   %buildroot%_sysconfdir/jupyter/jupyter_server_config.d/

%check
%pyproject_run_pytest

%files
%doc *.md
%_bindir/%pypi_name
%_bindir/%pypi_name-config
%dir %_sysconfdir/jupyter/
%dir %_sysconfdir/jupyter/jupyter_notebook_config.d/
%dir %_sysconfdir/jupyter/jupyter_server_config.d/
%config(noreplace) %_sysconfdir/jupyter/jupyter_notebook_config.d/%pypi_name.json
%config(noreplace) %_sysconfdir/jupyter/jupyter_server_config.d/%pypi_name.json
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/jupyterlab_%pypi_name/
%python3_sitelibdir/%{pypi_name}_config/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Thu Dec 24 2026 Alexander Burmatov <thatman@altlinux.org> 1.19.8-alt1
- Initial build for Sisyphus.
