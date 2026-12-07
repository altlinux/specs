%define _unpackaged_files_terminate_build 1
%global import_path k8s.io/helm
Name:     helm
Version:  4.3.3
Release:  alt1

Summary:  The Kubernetes Package Manager
License:  Apache-2.0
Group:    Development/Tools
Url:      https://github.com/helm/helm

Packager: Mikhail Gordeev <obirvalger@altlinux.org>

Source:   %name-%version.tar

BuildRequires(pre): rpm-build-golang
BuildRequires: golang

%description
Helm is a tool for managing Kubernetes charts. Charts are packages of
pre-configured Kubernetes resources.

%prep
%setup

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"
export LDFLAGS="\
    -X helm.sh/helm/v4/internal/version.version=%version \
    -X helm.sh/helm/v4/internal/version.gitTreeState=clean \
    $LDFLAGS \
"

%golang_prepare

pushd "$BUILDDIR"/src/%import_path
%golang_build cmd/helm
popd
"$BUILDDIR"/bin/helm completion bash > helm-bash-completion
"$BUILDDIR"/bin/helm completion zsh > helm-zsh-completion

%install
export BUILDDIR="$PWD/.build"
export IGNORE_SOURCES=1

%golang_install

install -Dm 644 helm-zsh-completion %buildroot/%_datadir/zsh/site-functions/_%name
install -Dm 644 helm-bash-completion %buildroot/%_sysconfdir/bash_completion.d/%name

%files
%doc README.md
%_bindir/%name
%_datadir/zsh/site-functions/_%name
%_sysconfdir/bash_completion.d/%name

%changelog
* Mon Dec 07 2026 Mikhail Gordeev <obirvalger@altlinux.org> 4.3.3-alt1
- new version 4.3.3

* Wed Nov 18 2026 Mikhail Gordeev <obirvalger@altlinux.org> 4.3.2-alt1
- new version 4.3.2

* Mon Oct 26 2026 Mikhail Gordeev <obirvalger@altlinux.org> 4.3.1-alt1
- new version 4.3.1

* Thu Sep 10 2026 Mikhail Gordeev <obirvalger@altlinux.org> 4.3.0-alt1
- new version 4.3.0

* Mon Aug 10 2026 Mikhail Gordeev <obirvalger@altlinux.org> 4.2.3-alt1
- new version 4.2.3

* Fri Jul 03 2026 Mikhail Gordeev <obirvalger@altlinux.org> 4.2.2-alt1
- new version 4.2.2

* Mon May 18 2026 Mikhail Gordeev <obirvalger@altlinux.org> 4.2.0-alt1
- new version 4.2.0

* Fri May 08 2026 Mikhail Gordeev <obirvalger@altlinux.org> 4.1.4-alt1
- new version 4.1.4

* Wed Mar 25 2026 Mikhail Gordeev <obirvalger@altlinux.org> 4.1.3-alt1
- new version 4.1.3

* Fri Jan 16 2026 Mikhail Gordeev <obirvalger@altlinux.org> 4.0.5-alt1
- new version 4.0.5

* Mon Sep 08 2025 Mikhail Gordeev <obirvalger@altlinux.org> 3.18.6-alt1
- new version 3.18.6

* Tue Jul 22 2025 Mikhail Gordeev <obirvalger@altlinux.org> 3.18.4-alt1
- new version 3.18.4

* Fri Jan 10 2025 Mikhail Gordeev <obirvalger@altlinux.org> 3.16.4-alt1
- new version 3.16.4 (Closes: 52664)

* Mon May 29 2023 Mikhail Gordeev <obirvalger@altlinux.org> 3.12.0-alt1
- new version 3.12.0

* Tue May 02 2023 Mikhail Gordeev <obirvalger@altlinux.org> 3.11.3-alt1
- new version 3.11.3
- (Fixes: CVE-2022-23524, CVE-2022-23525, CVE-2022-23526, CVE-2023-25165)

* Sat Dec 03 2022 Mikhail Gordeev <obirvalger@altlinux.org> 3.10.2-alt1
- new version 3.10.2
- (Fixes: CVE-2022-36055 CVE-2022-36049 CVE-2021-32690 CVE-2021-21303)

* Mon Nov 23 2020 Aleksei Nikiforov <darktemplar@altlinux.org> 3.4.1-alt1
- Updated to upstream version 3.4.1 (Fixes: CVE-2020-4053, CVE-2020-11013,
  CVE-2020-15184, CVE-2020-15185, CVE-2020-15186, CVE-2020-15187).

* Fri Mar 20 2020 Mikhail Gordeev <obirvalger@altlinux.org> 3.1.2-alt1
- new version 3.1.2

* Wed Oct 03 2018 Mikhail Gordeev <obirvalger@altlinux.org> 2.11.0-alt1
- Initial build for Sisyphus
