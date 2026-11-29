%define pypi_name pgvector

Name: python3-module-pgvector
Version: 0.5.1
Release: alt1

Summary: Python support for the pgvector PostgreSQL extension

License: MIT
Group: Development/Python3
URL: https://github.com/pgvector/pgvector-python
# Source-url: %__pypi_url %pypi_name
Source: %name-%version.tar

BuildArch: noarch
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel

%add_python3_req_skip django peewee pg8000 psycopg
%add_python3_req_skip django.contrib.postgres.indexes django.contrib.postgres.operations
%add_python3_req_skip django.db.models pg8000.native psycopg.abc psycopg.adapt
%add_python3_req_skip psycopg.pq psycopg.types

%description
Python support for the pgvector PostgreSQL extension, including SQLAlchemy,
Psycopg, asyncpg, Django, and other database adapters.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%python3_sitelibdir/pgvector/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Sat Nov 28 2026 Vitaly Lipatov <lav@altlinux.ru> 0.5.1-alt1
- initial build.
