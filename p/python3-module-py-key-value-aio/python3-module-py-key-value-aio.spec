%define _unpackaged_files_terminate_build 1
%define pypi_name py-key-value-aio
%define mod_name key_value

# tests require running docker with a lot of images
%def_without check

Name: python3-module-%pypi_name
Version: 0.5.0
Release: alt1

Summary: Async Key-Value Store - A pluggable interface for KV Stores
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/py-key-value-aio/
Vcs: https://github.com/strawgate/py-key-value

BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0
%pyproject_configure_pypi_subpackage filetree
%pyproject_configure_pypi_subpackage memory
%pyproject_configure_pypi_subpackage redis
%dnl %pyproject_configure_pypi_subpackage aerospike
%dnl %pyproject_configure_pypi_subpackage azure-tables
%dnl %pyproject_configure_pypi_subpackage chdb
%dnl %pyproject_configure_pypi_subpackage disk
%dnl %pyproject_configure_pypi_subpackage docs
%dnl %pyproject_configure_pypi_subpackage duckdb
%dnl %pyproject_configure_pypi_subpackage dynamodb
%dnl %pyproject_configure_pypi_subpackage elasticsearch
%dnl %pyproject_configure_pypi_subpackage firestore
%dnl %pyproject_configure_pypi_subpackage keyring
%dnl %pyproject_configure_pypi_subpackage keyring-linux
%dnl %pyproject_configure_pypi_subpackage memcached
%dnl %pyproject_configure_pypi_subpackage mongodb
%dnl %pyproject_configure_pypi_subpackage opensearch
%dnl %pyproject_configure_pypi_subpackage postgresql
%dnl %pyproject_configure_pypi_subpackage pydantic
%dnl %pyproject_configure_pypi_subpackage rocksdb
%dnl %pyproject_configure_pypi_subpackage s3
%dnl %pyproject_configure_pypi_subpackage valkey
%dnl %pyproject_configure_pypi_subpackage vault
%dnl %pyproject_configure_pypi_subpackage wrappers-encryption

%description
%summary.

%prep
%setup
%autopatch -p1
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest -vra

%files
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Tue Dec 15 2026 Anton Zhukharev <ancieg@altlinux.org> 0.5.0-alt1
- Updated to 0.5.0.

* Wed Aug 19 2026 Anton Zhukharev <ancieg@altlinux.org> 0.4.5-alt1
- Packaged for ALT Sisyphus.
