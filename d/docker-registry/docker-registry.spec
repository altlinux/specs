%global import_path github.com/docker/distribution
Name:     docker-registry
Version:  3.1.5
Release:  alt1

Summary:  The Docker toolset to pack, ship, store, and deliver content
License:  Apache-2.0
Group:    Other
Url:      https://github.com/docker/distribution

Packager: Mikhail Gordeev <obirvalger@altlinux.org>


Source:   %name-%version.tar
Source1:  docker-registry.service
Source2:  config.yml

BuildRequires(pre): rpm-build-golang
BuildRequires: golang

%description
%summary

%prep
%setup

%build
export GO111MODULE=auto
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"
export LDFLAGS="${LDFLAGS:-} -X github.com/distribution/distribution/v3/version.version=%version"

%golang_prepare

cd .build/src/%import_path
%golang_build cmd/registry

%install
export BUILDDIR="$PWD/.build"
export IGNORE_SOURCES=1

%golang_install

mv %buildroot%_bindir/{,docker-}registry

install -pDm 0644 %SOURCE1 %buildroot%_unitdir/%name.service
install -pDm 0644 %SOURCE2 %buildroot%_sysconfdir/%name/config.yml

mkdir -p %buildroot/%_localstatedir/%name

%post
%post_service %name

%preun
%preun_service %name

%files
%_bindir/docker-registry
%doc README.md
%dir %_sysconfdir/%name
%config(noreplace) %_sysconfdir/%name/config.yml
%_unitdir/%name.service
%dir %_localstatedir/%name

%changelog
* Wed Dec 23 2026 Mikhail Gordeev <obirvalger@altlinux.org> 3.1.5-alt1
- New version 3.1.5.

* Wed Dec 09 2026 Mikhail Gordeev <obirvalger@altlinux.org> 3.1.4-alt1
- New version 3.1.4.

* Fri Dec 04 2026 Mikhail Gordeev <obirvalger@altlinux.org> 3.1.3-alt1
- New version 3.1.3.

* Fri Sep 25 2026 Mikhail Gordeev <obirvalger@altlinux.org> 3.1.2-alt1
- New version 3.1.2.

* Wed May 08 2024 Alexey Sheplyakov <asheplyakov@altlinux.org> 2.8.3-alt2
- NMU: fixed FTBFS on LoongArch.

* Tue Oct 31 2023 Mikhail Gordeev <obirvalger@altlinux.org> 2.8.3-alt1
- New version 2.8.3.

* Thu May 11 2023 Mikhail Gordeev <obirvalger@altlinux.org> 2.8.2-alt1
- New version 2.8.2.

* Fri Mar 24 2023 Mikhail Gordeev <obirvalger@altlinux.org> 2.8.1-alt2
- Add service macros

* Fri Apr 15 2022 Mikhail Gordeev <obirvalger@altlinux.org> 2.8.1-alt1
- new version 2.8.1

* Tue Mar 01 2022 Mikhail Gordeev <obirvalger@altlinux.org> 2.8.0-alt1
- new version 2.8.0

* Tue Feb 23 2021 Mikhail Gordeev <obirvalger@altlinux.org> 2.7.1-alt2
- Set GO111MODULE=auto to build with go 1.16

* Thu Apr 02 2020 Mikhail Gordeev <obirvalger@altlinux.org> 2.7.1-alt1
- new version 2.7.1

* Thu Sep 27 2018 Mikhail Gordeev <obirvalger@altlinux.org> 2.6.2-alt1
- Initial build for Sisyphus
