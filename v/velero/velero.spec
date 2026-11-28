%global import_path github.com/velero-io/velero

Name:     velero
Version:  1.19.0
Release:  alt1

Summary:  Backup and migrate Kubernetes applications and their persistent volumes
License:  Apache-2.0
Group:    Archiving/Backup 
Url:      https://velero.io/
# repacked https://github.com/vmware-tanzu/%name/archive/refs/tags/v%version.tar.gz

ExclusiveArch: %go_arches
Source:   %name-%version.tar
Patch3500: kopia-localfs-loongarch64.patch

BuildRequires(pre): rpm-build-golang
BuildRequires: golang

%description
Velero is an open source tool to safely backup and restore, \
perform disaster recovery, and migrate Kubernetes cluster resources \
and persistent volumes.

%prep
%setup
%patch3500 -p1

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"

%golang_prepare

pushd $BUILDDIR/src/%import_path
%golang_build ./cmd/%name
%golang_build ./cmd/%name-restore-helper
popd

%install
export BUILDDIR="$PWD/.build"
export IGNORE_SOURCES=1

%golang_install

%files
%_bindir/*
%doc *.md

%changelog
* Sat Nov 28 2026 Nikolay Burykin <bne@altlinux.org> 1.19.0-alt1
- 1.19.0

* Sat Oct 31 2026 Nikolay Burykin <bne@altlinux.org> 1.18.4-alt1
- 1.18.4

* Sat May 23 2026 Nikolay Burykin <bne@altlinux.org> 1.18.1-alt1
- 1.18.1

* Wed Dec 31 2025 Nikolay Burykin <bne@altlinux.org> 1.17.1-alt1
- 1.17.1

* Sun Oct 05 2025 Nikolay Burykin <bne@altlinux.org> 1.17.0-alt1
- 1.17.0

* Sat Jun 07 2025 Nikolay Burykin <bne@altlinux.org> 1.16.1-alt1
- 1.16.1

* Sat Feb 08 2025 Nikolay Burykin <bne@altlinux.org> 1.15.2-alt1
- 1.15.2

* Sun Dec 08 2024 Nikolay Burykin <bne@altlinux.org> 1.15.0-alt1
- 1.15.0

* Sun Aug 04 2024 Nikolay Burykin <bne@altlinux.org> 1.14.0-alt1
- 1.14.0

* Fri May 03 2024 Alexey Sheplyakov <asheplyakov@altlinux.org> 1.13.2-alt2
- NMU: fixed FTBFS on LoongArch

* Thu May 02 2024 Nikolay Burykin <bne@altlinux.org> 1.13.2-alt1
- 1.13.2

* Mon Aug 14 2023 Nikolay Burykin <bne@altlinux.org> 1.11.1-alt1
- 1.11.1

* Mon Feb 06 2023 Nikolay Burykin <bne@altlinux.org> 1.10.1-alt1
- 1.10.1

* Fri Oct 07 2022 Nikolay Burykin <bne@altlinux.org> 1.9.2-alt1
- Initial build for Sisyphus
