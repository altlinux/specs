Name:    pgbackrest
Version: 2.60.1
Release: alt1

Summary: Reliable PostgreSQL Backup & Restore
License: MIT
Group:   Other

Url:     https://github.com/pgbackrest/pgbackrest
Source: %name-%version.tar
Source1: %name.conf

BuildRequires(pre): meson

BuildRequires: libpq-devel
BuildRequires: libssl-devel
BuildRequires: libxml2-devel
BuildRequires: libyaml-devel
BuildRequires: zlib-devel
BuildRequires: bzlib-devel
BuildRequires: liblz4-devel
BuildRequires: libzstd-devel
BuildRequires: libssh2-devel
BuildRequires: python3-module-yaml

%description
pgBackRest aims to be a reliable, easy-to-use backup and restore \
solution that can seamlessly scale up to the largest databases and \
workloads by utilizing algorithms that are optimized for \
database-specific requirements.

The following features are available:
- Parallel backup & restore
- Local or remote operation
- Full, incremental, differential backups
- Backup rotation & archive expiration
- Backup integrity
- Page checksums
- Backup resume
- Streaming compression & checksums
- Delta restore
- Parallel, asynchronous WAL push & get
- Tablespace & link support
- Amazon S3 support
- Encryption
- Compatibility with PostgreSQL >= 8.3

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install
mkdir -p %buildroot/%_localstatedir/%name/log
mkdir -p %buildroot/%_sysconfdir/%name
cp %SOURCE1 %buildroot/%_sysconfdir/%name/

%files
%doc *.md
%_bindir/*
%dir %attr(700,postgres,postgres) %_localstatedir/%name
%dir %attr(700,postgres,postgres) %_localstatedir/%name/log
%config(noreplace) %_sysconfdir/%name/%name.conf

%changelog
* Sun Dec 20 2026 Alexei Takaseev <taf@altlinux.org> 2.60.1-alt1
- 2.60.1

* Tue Nov 24 2026 Alexei Takaseev <taf@altlinux.org> 2.60.0-alt1
- 2.60.0

* Mon Jan 26 2026 Alexei Takaseev <taf@altlinux.org> 2.58.0-alt1
- 2.58.0

* Thu Oct 23 2025 Kirill Izmestev <felixz@altlinux.org> 2.57.0-alt2
- Add config and directories for backups (ALT#54317).

* Wed Oct 22 2025 Alexei Takaseev <taf@altlinux.org> 2.57.0-alt1
- 2.57.0
- Add support PostgreSQL 18
- Use meson for build

* Thu Oct 02 2025 Alexei Takaseev <taf@altlinux.org> 2.54.2-alt2
- Change BR: libpq5-devel -> libpq-devel

* Thu Apr 10 2025 Kirill Izmestev <felixz@altlinux.org> 2.54.2-alt1
- new version 2.54.2

* Fri Apr 07 2023 Nikolay Burykin <bne@altlinux.org> 2.45-alt1
- Initial build for Sisyphus
