Name: matrix-max
Version: 0.2.1
Release: alt1

Summary: Matrix and MAX messenger userbot bridge

License: MIT
Group: Networking/Instant messaging
URL: https://github.com/elizqmill/matrix-max
# Source-url: https://github.com/elizqmill/matrix-max/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Source1: %name.service
Source2: %name.sysusers.conf
Source3: config.yaml.example
Source4: README.ALT.md
Source5: README.ALT.ru.md
Source6: %name-check-config

BuildArch: noarch
AutoProv: nopython3
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3 python3-module-hatchling
BuildRequires: python3-module-pytest python3-module-pytest-asyncio
BuildRequires: python3-module-maxapi >= 2.4.0
BuildRequires: python3-module-matrix-nio >= 0.25.2
BuildRequires: python3-module-aiosqlite python3-module-yaml
BuildRequires: python3-module-pydantic python3-module-aiohttp

%description
A userbot bridge between Matrix and the MAX messenger, using PyMax and
matrix-nio. It connects a personal MAX account to private Matrix portal
rooms and synchronizes messages and attachments in both directions.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install
install -Dm755 %SOURCE6 %buildroot%_libexecdir/%name-check-config
install -Dm644 %SOURCE1 %buildroot%_unitdir/%name.service
install -Dm644 %SOURCE2 %buildroot%_sysusersdir/%name.conf
install -Dm640 %SOURCE3 %buildroot%_sysconfdir/%name/config.yaml.example
install -m644 %SOURCE4 %SOURCE5 .

%check
%pyproject_run_pytest
%pyproject_run -- python3 scripts/smoke.py

%pre
%sysusers_create_package %name %SOURCE2

%post
%post_systemd_postponed %name

%preun
%preun_systemd %name

%files
%doc README.md LICENSE README.ALT.md README.ALT.ru.md
%_bindir/%name
%_libexecdir/%name-check-config
%python3_sitelibdir/matrix_max/
%python3_sitelibdir/%{pyproject_distinfo matrix-max}/
%_unitdir/%name.service
%_sysusersdir/%name.conf
%dir %attr(0750,root,matrix-max) %_sysconfdir/%name
%config(noreplace) %attr(0640,root,matrix-max) %_sysconfdir/%name/config.yaml.example

%changelog
* Wed Dec 02 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.1-alt1
- initial build for Sisyphus.

