%define pg_ver 18-1C
%define enable_llvm %(if pg_server_config --configure | grep -q LLVM_CONFIG ; then echo 1; else echo 0; fi)

Name: postgresql%pg_ver-pg_anonymize
Version: 0.0.1
Release: alt2

Summary: The pg_anonymize is a PostgreSQL extension that allows to perform data anonymization transparently on the database
License: GPLv3
Group: Databases
Url: https://github.com/rjuju/pg_anonymize.git

Source: %name-%version.tar

BuildRequires: postgresql%pg_ver-server-devel

Requires: postgresql%pg_ver-server

%description
The pg_anonymize is a PostgreSQL extension that allows to perform data
anonymization transparently on the database

%prep
%setup

%build
%make_build PG_CONFIG=/usr/bin/pg_server_config

%install
%makeinstall_std

%files
%doc LICENSE README.md
%_libdir/pgsql/*.so
%if %{enable_llvm}
%_libdir/pgsql/bitcode/*
%endif

%changelog
* Sun Dec 20 2026 Alexei Takaseev <taf@altlinux.org> 0.0.1-alt2
- Add support for PostgreSQL 19

* Fri Dec 18 2026 Alexei Takaseev <taf@altlinux.org> 0.0.1-alt1
- Initial build for ALT Linux
