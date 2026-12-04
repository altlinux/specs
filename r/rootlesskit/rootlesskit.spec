%global import_path github.com/rootless-containers/rootlesskit
Name:     rootlesskit
Version:  3.4.0
Release:  alt1

Summary:  Linux-native "fake root" for implementing rootless containers
License:  Apache-2.0
Group:    System/Configuration/Other
Url:      https://github.com/rootless-containers/rootlesskit

Packager: Mikhail Gordeev <obirvalger@altlinux.org>

Source:   %name-%version.tar

BuildRequires(pre): rpm-build-golang
BuildRequires: golang

Requires: shadow-submap

%description
RootlessKit is a Linux-native implementation of "fake root" using
user_namespaces(7).

The purpose of RootlessKit is to run Docker and Kubernetes as an unprivileged
user (known as "Rootless mode"), so as to protect the real root on the host
from potential container-breakout attacks.

%prep
%setup
sed -i 's/^const Version = .*/const Version = "%version"/' pkg/version/version.go

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"

%golang_prepare

cd .build/src/%import_path
%golang_build cmd/rootlesskit cmd/rootlessctl cmd/rootlesskit-docker-proxy

%install
export BUILDDIR="$PWD/.build"
export IGNORE_SOURCES=1

%golang_install

mkdir -p %buildroot%_sysctldir
cat > %buildroot%_sysctldir/80-rootlesskit.conf << EOF
kernel.userns_restrict = 0
EOF

%pre
%pre_control newgidmap newuidmap

%post
%post_control newgidmap newuidmap

%files
%_bindir/*
%_sysctldir/80-rootlesskit.conf
%doc *.md

%changelog
* Wed Dec 02 2026 Mikhail Gordeev <obirvalger@altlinux.org> 3.4.0-alt1
- new version 3.4.0

* Wed Oct 21 2026 Mikhail Gordeev <obirvalger@altlinux.org> 3.3.0-alt1
- new version 3.3.0

* Mon Sep 21 2026 Mikhail Gordeev <obirvalger@altlinux.org> 3.2.0-alt1
- new version 3.2.0

* Wed Aug 05 2026 Mikhail Gordeev <obirvalger@altlinux.org> 3.1.0-alt1
- new version 3.1.0

* Mon Jul 13 2026 Mikhail Gordeev <obirvalger@altlinux.org> 3.0.2-alt1
- new version 3.0.2

* Wed May 27 2026 Mikhail Gordeev <obirvalger@altlinux.org> 3.0.1-alt1
- new version 3.0.1

* Mon Apr 20 2026 Mikhail Gordeev <obirvalger@altlinux.org> 3.0.0-alt1
- new version 3.0.0

* Mon Dec 22 2025 Mikhail Gordeev <obirvalger@altlinux.org> 2.3.6-alt1
- new version 2.3.6

* Sun May 11 2025 Mikhail Gordeev <obirvalger@altlinux.org> 2.3.5-alt1
- new version 2.3.5

* Mon Mar 10 2025 Mikhail Gordeev <obirvalger@altlinux.org> 2.3.4-alt1
- new version 2.3.4

* Mon Jan 20 2025 Mikhail Gordeev <obirvalger@altlinux.org> 2.3.2-alt1
- new version 2.3.2

* Mon Aug 19 2024 Mikhail Gordeev <obirvalger@altlinux.org> 2.3.1-alt1
- new version 2.3.1

* Thu Jul 18 2024 Mikhail Gordeev <obirvalger@altlinux.org> 2.2.0-alt1
- new version 2.2.0

* Mon May 06 2024 Mikhail Gordeev <obirvalger@altlinux.org> 2.1.0-alt1
- new version 2.1.0

* Thu Mar 07 2024 Mikhail Gordeev <obirvalger@altlinux.org> 2.0.2-alt1
- new version 2.0.2

* Thu Jun 01 2023 Mikhail Gordeev <obirvalger@altlinux.org> 1.1.1-alt1
- new version 1.1.1

* Wed Mar 01 2023 Mikhail Gordeev <obirvalger@altlinux.org> 1.1.0-alt2
- Use control macros

* Thu Jan 19 2023 Mikhail Gordeev <obirvalger@altlinux.org> 1.1.0-alt1
- new version 1.1.0

* Tue Feb 01 2022 Mikhail Gordeev <obirvalger@altlinux.org> 0.14.6-alt1
- Initial build for Sisyphus
