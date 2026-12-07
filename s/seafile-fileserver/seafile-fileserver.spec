Name: seafile-fileserver
Version: 13.0.30
Release: alt1

Summary: Seafile Go fileserver

# LICENSE.txt grants AGPLv3 only, plus its OpenSSL linking permission.
# The statically linked Go modules retain the additional licenses below.
License: AGPL-3.0-only WITH GPL-3.0-linking-source-exception AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND MIT AND MPL-2.0
Group: Networking/Other
ExclusiveArch: x86_64
URL: https://github.com/haiwen/seafile-server
# Source-url: https://github.com/haiwen/seafile-server/archive/refs/tags/v%version-server.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: seafile-fileserver.service

BuildRequires(pre): rpm-macros-systemd
BuildRequires: golang

%description
Go HTTP fileserver component for the Seafile file synchronization platform.

%prep
%setup -a1
mv vendor fileserver/

%build
cd fileserver
GOPROXY=off GOSUMDB=off go build -mod=vendor -trimpath -buildvcs=false -o seafile-fileserver .

%check
cd fileserver
# RPC and repository-manager tests require a running Seafile/MySQL stack.
# Run these during the service integration test, not in the build chroot.
GOPROXY=off GOSUMDB=off go test -mod=vendor -p 1 ./blockmgr ./commitmgr ./diff ./fsmgr ./objstore

%install
# Preserve the notices of statically linked dependencies with their paths.
mkdir vendor-licenses
(cd fileserver/vendor && find . -type f \( -iname 'license*' -o -iname 'copying*' -o -name NOTICE -o -name PATENTS \) -exec cp --parents -t "$OLDPWD/vendor-licenses" {} +)

install -D -m 0755 fileserver/seafile-fileserver %buildroot%_bindir/seafile-fileserver

install -D -m 0644 %SOURCE2 %buildroot%_unitdir/seafile-fileserver.service

%post
%post_systemd_postponed seafile-fileserver.service

%preun
%preun_systemd seafile-fileserver.service

%files
%_unitdir/seafile-fileserver.service
%doc LICENSE.txt README.markdown vendor-licenses
%_bindir/seafile-fileserver

%changelog
* Sat Nov 28 2026 Vitaly Lipatov <lav@altlinux.ru> 13.0.30-alt1
- initial build for Sisyphus
