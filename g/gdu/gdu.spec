Name: gdu
Version: 6.0.0
Release: alt1

Summary: Fast disk usage analyzer with console interface written in Go

Group: File tools
License: MIT
Url: https://github.com/dundee/gdu

Packager: Vitaly Lipatov <lav@altlinux.ru>

# Source-url: https://github.com/dundee/gdu/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar

Source1: %name-development-%version.tar

ExclusiveArch: %go_arches
ExcludeArch: %ix86

BuildRequires(pre): rpm-macros-golang

BuildRequires: rpm-build-golang

%description
GDU is a fast disk usage analyzer with console interface written in Go for Unix/Linux systems.

Gdu is intended primarily for SSD disks where it can fully utilize parallel processing.
However HDDs work as well, but the performance gain is not so huge.

%prep
%setup -a1

%build
export GOFLAGS="-mod=vendor -trimpath -modcacherw -pgo=default.pgo"
export LDFLAGS="-s -w -X 'github.com/dundee/gdu/v6/build.Version=%version-%release'"
#export CGO_ENABLED=0
%gobuild github.com/dundee/gdu/v6/cmd/gdu
#go build -o dist/%name

%install
install -D -p -m 755 %name %buildroot%_bindir/%name
install -Dpm 0755 %name.1 %buildroot%_man1dir/gdu.1

%files
%doc LICENSE.md README.md
%_man1dir/*
%_bindir/%name

%changelog
* Tue Dec 08 2026 Vitaly Lipatov <lav@altlinux.ru> 6.0.0-alt1
- new version 6.0.0
- updated the Go module path to v6.

* Sun Nov 08 2026 Vitaly Lipatov <lav@altlinux.ru> 5.39.0-alt1
- new version 5.39.0

* Tue Oct 06 2026 Vitaly Lipatov <lav@altlinux.ru> 5.38.0-alt1
- new version 5.38.0

* Tue May 05 2026 Vitaly Lipatov <lav@altlinux.ru> 5.36.1-alt1
- new version 5.36.1

* Sat Mar 07 2026 Vitaly Lipatov <lav@altlinux.ru> 5.33.0-alt1
- new version 5.33.0

* Fri Mar 06 2026 Vitaly Lipatov <lav@altlinux.ru> 5.32.0-alt1
- new version 5.32.0

* Thu Jun 19 2025 Vitaly Lipatov <lav@altlinux.ru> 5.31.0-alt1
- new version 5.31.0 (with rpmrb script)

* Sat Jan 25 2025 Vitaly Lipatov <lav@altlinux.ru> 5.30.1-alt1
- new version 5.30.1 (with rpmrb script)

* Mon Dec 02 2024 Vitaly Lipatov <lav@altlinux.ru> 5.29.0-alt1
- new version 5.29.0 (with rpmrb script)

* Mon Apr 22 2024 Alexey Sheplyakov <asheplyakov@altlinux.org> 5.27.0-alt2
- NMU: fixed FTBFS on LoongArch (don't try to build a static binary)

* Wed Apr 17 2024 Vitaly Lipatov <lav@altlinux.ru> 5.27.0-alt1
- initial build for ALT Sisyphus
