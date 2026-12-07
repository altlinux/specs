%define _unpackaged_files_terminate_build 1

%global provider        github
%global provider_tld    com
%global project         docker
%global repo            docker
%global servicename     docker

%global import_path %{provider}.%{provider_tld}/%{project}/%{repo}
%global commit      54cd494d0b39abfc7a958fcc876f706271f8b909
%global shortcommit %(c=%{commit}; echo ${c:0:7})

Name:    docker-engine
Version: 29.10.1
Release: alt1
Summary: The open-source application container engine
License: Apache-2.0
Group: System/Configuration/Other

Url: https://github.com/moby/moby
ExclusiveArch: %go_arches
ExcludeArch: %ix86
Conflicts: docker

Source0: %name-%version.tar
Source1: %servicename.service
Source2: %servicename.init
Source3: %servicename.sysconf
Source4: %servicename-storage.sysconf
Source5: daemon.json

BuildRequires(pre): rpm-build-golang
BuildRequires: /proc gcc golang >= 1.3 systemd-devel libdevmapper-devel libseccomp-devel libnftables-devel
Requires: tar xz
Provides: docker-io = %version-%release
Provides: docker-ce = %version-%release
Obsoletes: docker-io <= 17.05.0
Obsoletes: docker-io-devel <= 17.05.0
Obsoletes: docker-ce < 20.10.0
Requires: /usr/bin/docker-proxy
Requires: docker-containerd >= 1.0.2-alt1
Requires: docker-runc >= 1.0.0-alt4.rc5
Requires: docker-init >= 0.17.0-alt1
Requires: docker-cli >= 20.10.0-alt1.rc2
Requires: iptables

# do not extract debuginfo
%define __find_debuginfo_files %nil

%description
Docker Engine is an open source containerization technology for building and
containerizing your applications. Docker Engine acts as a client-server application with:

* A server with a long-running daemon process dockerd.
* APIs which specify interfaces that programs can use to talk to and instruct the Docker daemon.
* A command line interface (CLI) client docker

%package rootless
Summary: Use docker rootless
Group: System/Configuration/Other
Requires: rootlesskit %name slirp4netns

%description rootless
%summary

%package -n docker-proxy
Summary: docker-proxy util
Group: Development/Other

%description -n docker-proxy
This package provides docker-proxy util.

%prep
%setup
#%autopatch -p1

%build
# Temporary workaround to build with golang 1.16. Waiting for upstream to
# add go modules support.
#export GO111MODULE=off
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="%go_path:$BUILDDIR"

%golang_prepare

export DOCKER_GITCOMMIT=%{shortcommit}
export DOCKER_BUILDTAGS='selinux journald pkcs11 seccomp'
export VERSION=%{version}
hack/make.sh dynbinary

%install
# install binary
install -d %{buildroot}%{_bindir}
install -p -m 755 bundles/dynbinary-daemon/dockerd %{buildroot}%{_bindir}/dockerd
install -p -m 755 bundles/dynbinary-daemon/docker-proxy %{buildroot}%{_bindir}/docker-proxy

# install storage dir
install -d %{buildroot}%{_sharedstatedir}/%{servicename}

# install systemd/init scripts
install -p -D -m 644 altlinux/%{servicename}.service %{buildroot}%{_unitdir}/%{servicename}.service
install -p -m 644 contrib/init/systemd/docker.socket %{buildroot}%{_unitdir}/
install -p -D -m 755 altlinux/%{servicename}.init %{buildroot}%{_initddir}/%{servicename}

install -d %buildroot%_sysconfdir/sysconfig
install -p -m 644 altlinux/docker.sysconf %buildroot%_sysconfdir/sysconfig/docker
install -p -m 644 altlinux/docker-storage.sysconf %buildroot%_sysconfdir/sysconfig/docker-storage

install -d %buildroot%_sysconfdir/docker
install -p -m 644 altlinux/daemon.json %buildroot%_sysconfdir/docker/daemon.json

# install rootless scripts
install -p -D -m 755 contrib/dockerd-rootless-setuptool.sh %{buildroot}%{_bindir}/dockerd-rootless-setuptool.sh
install -p -D -m 755 contrib/dockerd-rootless.sh %{buildroot}%{_bindir}/dockerd-rootless.sh

%pre
getent group docker > /dev/null || %{_sbindir}/groupadd -r docker
exit 0

%post
%post_service docker

%preun
%preun_service docker

%files rootless
%_bindir/dockerd-rootless-setuptool.sh
%_bindir/dockerd-rootless.sh

%files -n docker-proxy
%_bindir/docker-proxy

%files
%doc AUTHORS LICENSE
%doc MAINTAINERS NOTICE
%doc CONTRIBUTING.md README.md
%config(noreplace) %{_sysconfdir}/sysconfig/docker
%config(noreplace) %{_sysconfdir}/sysconfig/docker-storage
%config(noreplace) %{_sysconfdir}/docker/daemon.json
%{_bindir}/dockerd
%{_unitdir}/docker.service
%{_unitdir}/docker.socket
%_initdir/docker
%dir %{_sharedstatedir}/docker

%changelog
* Mon Dec 07 2026 Ivan Khanas <xeno@altlinux.org> 29.10.1-alt1
- New version.

* Thu Oct 15 2026 Ivan Khanas <xeno@altlinux.org> 29.9.1-alt1
- New version.

* Tue Aug 11 2026 Vladimir Didenko <cow@altlinux.org> 29.7.2-alt1
- 29.7.2

* Mon Aug 3 2026 Vladimir Didenko <cow@altlinux.org> 29.7.1-alt1
- 29.7.1

* Fri Jul 31 2026 Vladimir Didenko <cow@altlinux.org> 29.7.0-alt1
- 29.7.0 (Fixes: CVE-2026-17106)

* Mon Jul 20 2026 Vladimir Didenko <cow@altlinux.org> 29.6.2-alt1
- 29.6.2 (Fixes: CVE-2026-15793, CVE-2026-15792, CVE-2026-15791,
  CVE-2026-15789, CVE-2026-15788)

* Wed Jul 1 2026 Vladimir Didenko <cow@altlinux.org> 29.6.1-alt1
- 29.6.1

* Fri Jun 19 2026 Vladimir Didenko <cow@altlinux.org> 29.6.0-alt1
- 29.6.0

* Fri Jun 5 2026 Vladimir Didenko <cow@altlinux.org> 29.5.3-alt1
- 29.5.3

* Mon May 25 2026 Vladimir Didenko <cow@altlinux.org> 29.5.2-alt1
- 29.5.2

* Tue May 19 2026 Vladimir Didenko <cow@altlinux.org> 29.5.1-alt1
- 29.5.1

* Fri May 8 2026 Vladimir Didenko <cow@altlinux.org> 29.4.3-alt1
- 29.4.3

* Mon May 4 2026 Vladimir Didenko <cow@altlinux.org> 29.4.2-alt1
- 29.4.2

* Tue Apr 21 2026 Vladimir Didenko <cow@altlinux.org> 29.4.1-alt1
- 29.4.1

* Wed Apr 8 2026 Vladimir Didenko <cow@altlinux.org> 29.4.0-alt1
- 29.4.0

* Thu Mar 26 2026 Vladimir Didenko <cow@altlinux.org> 29.3.1-alt1
- 29.3.1

* Tue Mar 10 2026 Vladimir Didenko <cow@altlinux.org> 29.3.0-alt1
- 29.3.0

* Tue Feb 3 2026 Vladimir Didenko <cow@altlinux.org> 29.2.1-alt1
- 29.2.1

* Wed Jan 28 2026 Vladimir Didenko <cow@altlinux.org> 29.2.0-alt1
- 29.2.0

* Thu Jan 22 2026 Vladimir Didenko <cow@altlinux.org> 29.1.5-alt1
- 29.1.5

* Wed Jan 14 2026 Vladimir Didenko <cow@altlinux.org> 29.1.4-alt1
- 29.1.4

* Tue Dec 16 2025 Vladimir Didenko <cow@altlinux.org> 29.1.3-alt1
- 29.1.3

* Thu Dec 4 2025 Vladimir Didenko <cow@altlinux.org> 29.1.2-alt1
- 29.1.2

* Mon Dec 1 2025 Vladimir Didenko <cow@altlinux.org> 29.1.1-alt1
- 29.1.1

* Fri Nov 28 2025 Vladimir Didenko <cow@altlinux.org> 29.1.0-alt1
- 29.1.0

* Wed Nov 26 2025 Vladimir Didenko <cow@altlinux.org> 29.0.4-alt1
- 29.0.4

* Thu Nov 20 2025 Vladimir Didenko <cow@altlinux.org> 29.0.2-alt1
- 29.0.2

* Tue Nov 11 2025 Vladimir Didenko <cow@altlinux.org> 29.0.0-alt1.1
- exclude ix86 arches

* Tue Nov 11 2025 Vladimir Didenko <cow@altlinux.org> 29.0.0-alt1
- 29.0.0

* Tue Oct 14 2025 Vladimir Didenko <cow@altlinux.org> 28.5.1-alt1
- 28.5.1

* Mon Sep 8 2025 Vladimir Didenko <cow@altlinux.org> 28.4.0-alt1
- 28.4.0

* Thu Jul 31 2025 Vladimir Didenko <cow@altlinux.org> 28.3.3-alt1
- 28.3.3

* Fri Jul 11 2025 Vladimir Didenko <cow@altlinux.org> 28.3.2-alt1
- 28.3.2

* Thu Jul 3 2025 Vladimir Didenko <cow@altlinux.org> 28.3.1-alt1
- 28.3.1

* Wed Jun 25 2025 Vladimir Didenko <cow@altlinux.org> 28.3.0-alt1
- 28.3.0

* Tue Jun 3 2025 Vladimir Didenko <cow@altlinux.org> 28.2.2-alt1
- 28.2.2

* Thu May 29 2025 Vladimir Didenko <cow@altlinux.org> 28.2.1-alt1
- 28.2.1

* Fri Apr 18 2025 Vladimir Didenko <cow@altlinux.org> 28.1.1-alt1
- 28.1.1

* Thu Mar 27 2025 Vladimir Didenko <cow@altlinux.org> 28.0.4-alt1
- 28.0.4

* Fri Mar 21 2025 Vladimir Didenko <cow@altlinux.org> 28.0.2-alt1
- 28.0.2

* Fri Feb 28 2025 Vladimir Didenko <cow@altlinux.org> 28.0.1-alt1
- 28.0.1

* Mon Feb 24 2025 Vladimir Didenko <cow@altlinux.org> 28.0.0-alt2
- fix build on i386

* Mon Feb 24 2025 Vladimir Didenko <cow@altlinux.org> 28.0.0-alt1
- 28.0.0

* Thu Jan 23 2025 Vladimir Didenko <cow@altlinux.org> 27.5.1-alt1
- 27.5.1

* Thu Jan 16 2025 Vladimir Didenko <cow@altlinux.org> 27.5.0-alt1
- 27.5.0

* Fri Dec 20 2024 Vladimir Didenko <cow@altlinux.org> 27.4.1-alt1
- 27.4.1

* Mon Dec 16 2024 Vladimir Didenko <cow@altlinux.org> 27.4.0-alt1
- 27.4.0

* Fri Sep 20 2024 Vladimir Didenko <cow@altlinux.org> 27.3.0-alt1
- 27.3.0

* Thu Sep 12 2024 Vladimir Didenko <cow@altlinux.org> 27.2.1-alt1
- 27.2.1

* Wed Aug 28 2024 Vladimir Didenko <cow@altlinux.org> 27.2.0-alt1
- 27.2.0

* Wed Aug 14 2024 Vladimir Didenko <cow@altlinux.org> 27.1.2-alt1
- 27.1.2

* Wed Jul 24 2024 Vladimir Didenko <cow@altlinux.org> 27.1.1-alt1
- 27.1.1 (fixes: CVE-2024-41110)

* Tue Jul 2 2024 Vladimir Didenko <cow@altlinux.org> 27.0.3-alt1
- 27.0.3

* Fri Jun 28 2024 Vladimir Didenko <cow@altlinux.org> 27.0.2-alt1
- 27.0.2

* Mon Jun 10 2024 Vladimir Didenko <cow@altlinux.org> 26.1.4-alt1
- 26.1.4

* Mon May 20 2024 Vladimir Didenko <cow@altlinux.org> 26.1.3-alt1
- 26.1.3

* Thu May 2 2024 Vladimir Didenko <cow@altlinux.org> 26.1.1-alt1
- 26.1.1

* Wed Apr 24 2024 Vladimir Didenko <cow@altlinux.org> 26.1.0-alt1
- 26.1.0

* Mon Apr 22 2024 Vladimir Didenko <cow@altlinux.org> 26.0.2-alt1
- 26.0.2 (fixes: CVE-2024-32473)

* Fri Apr 12 2024 Vladimir Didenko <cow@altlinux.org> 26.0.1-alt1
- 26.0.1

* Thu Mar 21 2024 Vladimir Didenko <cow@altlinux.org> 26.0.0-alt1
- 26.0.0 (fixes: CVE-2024-29018)

* Mon Mar 11 2024 Vladimir Didenko <cow@altlinux.org> 25.0.4-alt1
- 25.0.4

* Thu Feb 8 2024 Vladimir Didenko <cow@altlinux.org> 25.0.3-alt1
- 25.0.3

* Mon Feb 5 2024 Vladimir Didenko <cow@altlinux.org> 25.0.2-alt1
- 25.0.2

* Fri Jan 26 2024 Vladimir Didenko <cow@altlinux.org> 25.0.1-alt1
- 25.0.1

* Tue Jan 23 2024 Vladimir Didenko <cow@altlinux.org> 25.0.0-alt1
- 25.0.0
- drop loongarch64 support patch (already supported by upstream)

* Thu Nov 02 2023 Ivan A. Melnikov <iv@altlinux.org> 24.0.7-alt1.1
- NMU: add patch for loongarch64 support

* Fri Oct 27 2023 Vladimir Didenko <cow@altlinux.org> 24.0.7-alt1
- 24.0.7

* Wed Sep 6 2023 Vladimir Didenko <cow@altlinux.org> 24.0.6-alt1
- 24.0.6

* Wed Jul 26 2023 Vladimir Didenko <cow@altlinux.org> 24.0.5-alt1
- 24.0.5

* Mon Jul 10 2023 Vladimir Didenko <cow@altlinux.org> 24.0.4-alt1
- 24.0.4

* Fri Jul 7 2023 Vladimir Didenko <cow@altlinux.org> 24.0.3-alt1
- 24.0.3

* Mon May 29 2023 Vladimir Didenko <cow@altlinux.org> 24.0.2-alt1
- 24.0.2

* Tue May 23 2023 Vladimir Didenko <cow@altlinux.org> 24.0.1-alt1
- 24.0.1

* Wed May 10 2023 Vladimir Didenko <cow@altlinux.org> 23.0.6-alt1
- 23.0.6

* Wed May 3 2023 Vladimir Didenko <cow@altlinux.org> 23.0.5-alt1
- 23.0.5

* Wed Apr 19 2023 Vladimir Didenko <cow@altlinux.org> 23.0.4-alt1
- 23.0.4

* Mon Apr 17 2023 Alexey Shabalin <shaba@altlinux.org> 23.0.3-alt2
- fix integration with flannel (ALT#45878),
  read DOCKER_NETWORK_OPTIONS from /run/flannel/docker

* Thu Apr 6 2023 Vladimir Didenko <cow@altlinux.org> 23.0.3-alt1
- 23.0.3

* Tue Apr 4 2023 Vladimir Didenko <cow@altlinux.org> 23.0.2-alt1
- 23.0.2

* Tue Mar 21 2023 Vladimir Didenko <cow@altlinux.org> 23.0.1-alt2
- Move udev rules config to /lib/udev/rules.d

* Mon Feb 13 2023 Vladimir Didenko <cow@altlinux.org> 23.0.1-alt1
- 23.0.1

* Thu Feb 2 2023 Vladimir Didenko <cow@altlinux.org> 23.0.0-alt3
- 23.0.0 release

* Sat Jan 21 2023 Vladimir Didenko <cow@altlinux.org> 23.0.0-alt2.rc3
- 23.0.0-rc3

* Fri Jan 20 2023 Vladimir Didenko <cow@altlinux.org> 23.0.0-alt1.rc2
- 23.0.0-rc2

* Fri Jan 20 2023 Vladimir Didenko <cow@altlinux.org> 20.10.23-alt1
- 20.10.23

* Mon Dec 19 2022 Vladimir Didenko <cow@altlinux.org> 20.10.22-alt1
- 20.10.22

* Fri Oct 28 2022 Vladimir Didenko <cow@altlinux.org> 20.10.21-alt1
- 20.10.21

* Thu Oct 20 2022 Vladimir Didenko <cow@altlinux.org> 20.10.20-alt1
- 20.10.20 (Fixes: CVE-2022-39253)

* Fri Oct 14 2022 Vladimir Didenko <cow@altlinux.org> 20.10.19-alt1
- 20.10.19

* Mon Sep 12 2022 Vladimir Didenko <cow@altlinux.org> 20.10.18-alt1
- 20.10.18 (Fixes: CVE-2022-36109)

* Wed Jun 8 2022 Vladimir Didenko <cow@altlinux.org> 20.10.17-alt1
- 20.10.17

* Tue May 17 2022 Vladimir Didenko <cow@altlinux.org> 20.10.16-alt1
- 20.10.16

* Thu May 12 2022 Vladimir Didenko <cow@altlinux.org> 20.10.15-alt1
- 20.10.15

* Mon Mar 28 2022 Vladimir Didenko <cow@altlinux.org> 20.10.14-alt1
- 20.10.14 (Fixes: CVE-2022-24769)

* Wed Mar 23 2022 Mikhail Gordeev <obirvalger@altlinux.org> 20.10.13-alt2
- add rootless subpackage

* Fri Mar 11 2022 Vladimir Didenko <cow@altlinux.org> 20.10.13-alt1
- 20.10.13

* Wed Dec 1 2021 Vladimir Didenko <cow@altlinux.org> 20.10.11-alt1
- 20.10.11

* Mon Oct 25 2021 Vladimir Didenko <cow@altlinux.org> 20.10.10-alt1
- 20.10.10

* Wed Oct 6 2021 Vladimir Didenko <cow@altlinux.org> 20.10.9-alt1
- 20.10.9 (Fixes: CVE-2021-39293)

* Thu Aug 5 2021 Vladimir Didenko <cow@altlinux.org> 20.10.8-alt1
- 20.10.8

* Fri Jun 18 2021 Vladimir Didenko <cow@altlinux.org> 20.10.7-alt1
- 20.10.7

* Fri Apr 30 2021 Vladimir Didenko <cow@altlinux.org> 20.10.6-alt1
- 20.10.6

* Thu Mar 11 2021 Vladimir Didenko <cow@altlinux.org> 20.10.5-alt1
- 20.10.5

* Sat Feb 20 2021 Vladimir Didenko <cow@altlinux.org> 20.10.3-alt2
- fix build with golang 1.16

* Tue Feb 09 2021 Vladimir Didenko <cow@altlinux.org> 20.10.3-alt1
- 20.10.3

* Tue Jan 12 2021 Vladimir Didenko <cow@altlinux.org> 20.10.2-alt1
- 20.10.2

* Wed Dec 23 2020 Vladimir Didenko <cow@altlinux.org> 20.10.1-alt1
- 20.10.1

* Wed Dec 9 2020 Vladimir Didenko <cow@altlinux.org> 20.10.0-alt2
- 20.10.0 release

* Fri Dec 4 2020 Vladimir Didenko <cow@altlinux.org> 20.10.0-alt1.rc2
- rename package to docker-engine because of new upstream repo
- 20.10.0-rc2

* Sat Oct 24 2020 Alexey Shabalin <shaba@altlinux.org> 19.03.13-alt2
- fix docker and dockerd --version
- update default docker daemon config (daemon.json)
- update systemd service unit and install docker.socket

* Wed Sep 30 2020 Vladimir Didenko <cow@altlinux.org> 19.03.13-alt1
- 19.03.13

* Fri Jul 3 2020 Vladimir Didenko <cow@altlinux.org> 19.03.12-alt1
- 19.03.12

* Fri Jun 5 2020 Vladimir Didenko <cow@altlinux.org> 19.03.11-alt1
- 19.03.11 (fixes: CVE-2020-13401)

* Fri May 29 2020 Vladimir Didenko <cow@altlinux.org> 19.03.10-alt1
- 19.03.10

* Thu Mar 12 2020 Vladimir Didenko <cow@altlinux.org> 19.03.8-alt1
- 19.03.8 (better mitigation for CVE-2019-14271)

* Tue Feb 18 2020 Vladimir Didenko <cow@altlinux.org> 19.03.6-alt1
- 19.03.6
- Fix license name

* Fri Nov 15 2019 Vladimir Didenko <cow@altlinux.org> 19.03.5-alt1
- 19.03.5

* Thu Oct 10 2019 Vladimir Didenko <cow@altlinux.org> 19.03.3-alt1
- 19.03.3

* Thu Sep 12 2019 Vladimir Didenko <cow@altlinux.org> 19.03.2-alt1
- 19.03.2

* Thu Sep 05 2019 Mikhail Gordeev <obirvalger@altlinux.org> 19.03.1-alt2
- Make udev rules not executable

* Wed Aug 7 2019 Vladimir Didenko <cow@altlinux.org> 19.03.1-alt1
- 19.03.1 (fixes CVE-2019-14271)

* Thu Jul 25 2019 Vladimir Didenko <cow@altlinux.org> 19.03.0-alt1
- 19.03.0

* Wed Jul 24 2019 Mikhail Gordeev <obirvalger@altlinux.org> 18.09.8-alt1
- 18.09.8

* Thu Jul 4 2019 Vladimir Didenko <cow@altlinux.org> 18.09.7-alt2
- fix spec file

* Thu Jul 4 2019 Vladimir Didenko <cow@altlinux.org> 18.09.7-alt1
- 18.09.7

* Wed May 8 2019 Vladimir Didenko <cow@altlinux.org> 18.09.6-alt1
- 18.09.6

* Wed Apr 17 2019 Vladimir Didenko <cow@altlinux.org> 18.09.5-alt1
- 18.09.5

* Wed Apr 10 2019 Vladimir Didenko <cow@altlinux.org> 18.09.4-alt1
- 18.09.4

* Fri Mar 22 2019 Alexey Shabalin <shaba@altlinux.org> 18.09.3-alt1
- 18.09.3
- build with seccomp support

* Fri Mar 15 2019 Mikhail Gordeev <obirvalger@altlinux.org> 18.09.1-alt2
- Change golang-github-cpuguy83-go-md2man to go-md2man in BuildRequires

* Tue Jan 29 2019 Vladimir Didenko <cow@altlinux.org> 18.09.1-alt1
- New version

* Thu Jan 17 2019 Mikhail Gordeev <obirvalger@altlinux.org> 18.09.0-alt4
- add iptables to requires

* Wed Jan 09 2019 Alexey Shabalin <shaba@altlinux.org> 18.09.0-alt3
- add completions for zsh and fish

* Tue Dec 25 2018 Vladimir Didenko <cow@altlinux.org> 18.09.0-alt2
- Use overlay2 storage driver by default

* Thu Nov 22 2018 Vladimir Didenko <cow@altlinux.org> 18.09.0-alt1
- New version

* Thu Aug 30 2018 Vladimir Didenko <cow@altlinux.org> 18.06.1-alt1
- New version

* Fri Jul 20 2018 Vladimir Didenko <cow@altlinux.org> 18.06.0-alt1.1
- remove unused build requirements

* Fri Jul 20 2018 Vladimir Didenko <cow@altlinux.org> 18.06.0-alt1
- New version

* Mon May 14 2018 Alexey Shabalin <shaba@altlinux.ru> 18.03.1-alt2
- define ExclusiveArch as  %%go_arches

* Thu May 10 2018 Vladimir Didenko <cow@altlinux.org> 18.03.1-alt1
- New version

* Thu Mar 22 2018 Vladimir Didenko <cow@altlinux.org> 18.03.0-alt1
- New version

* Wed Feb 7 2018 Vladimir Didenko <cow@altlinux.org> 18.02.0-alt2.rc2
- Support rename of docker-init to tini

* Wed Feb 7 2018 Vladimir Didenko <cow@altlinux.org> 18.02.0-alt1.rc2
- New version

* Mon Jan 15 2018 Vladimir Didenko <cow@altlinux.org> 18.01.0-alt1
- New version

* Tue Jan 9 2018 Vladimir Didenko <cow@altlinux.org> 17.12.0-alt1
- New version
- Remove devel package (seems useless)

* Tue May 16 2017 Vladimir Didenko <cow@altlinux.org> 17.05.0-alt1
- New version

* Fri Apr 7 2017 Vladimir Didenko <cow@altlinux.org> 17.04.0-alt1
- New version

* Mon Mar 6 2017 Vladimir Didenko <cow@altlinux.org> 17.03.0-alt1
- New version

* Fri Feb 10 2017 Vladimir Didenko <cow@altlinux.org> 1.13.1-alt1
- New version

* Wed Jan 25 2017 Vladimir Didenko <cow@altlinux.org> 1.13.0-alt1
- New version

* Fri Dec 16 2016 Vladimir Didenko <cow@altlinux.org> 1.12.5-alt1
- New version

* Tue Nov 29 2016 Vladimir Didenko <cow@altlinux.org> 1.12.3-alt1
- New version

* Wed Oct 12 2016 Vladimir Didenko <cow@altlinux.org> 1.12.2-alt1
- New version

* Tue Sep 20 2016 Alexandr Boltris <alex@altlinux.org> 1.12.1-alt2
- add docker-proxy. fixes #32489

* Fri Aug 19 2016 Vladimir Didenko <cow@altlinux.org> 1.12.1-alt1
- New version

* Tue Aug 2 2016 Vladimir Didenko <cow@altlinux.org> 1.12.0-alt1
- New version

* Thu Jun 2 2016 Vladimir Didenko <cow@altlinux.org> 1.11.2-alt1
- New version

* Fri May 6 2016 Vladimir Didenko <cow@altlinux.org> 1.11.1-alt1
- New version
- Remove manual provides

* Thu May 5 2016 Vladimir Didenko <cow@altlinux.org> 1.11.0-alt1
- New version

* Fri Mar 11 2016 Vladimir Didenko <cow@altlinux.org> 1.10.3-alt1
- New version

* Thu Feb 25 2016 Vladimir Didenko <cow@altlinux.org> 1.10.2-alt1
- New version

* Tue Feb 16 2016 Vladimir Didenko <cow@altlinux.org> 1.10.1-alt1
- New version
- Restore bash completions

* Wed Feb 10 2016 Vladimir Didenko <cow@altlinux.org> 1.10.0-alt1.1
- fix provides

* Mon Feb 8 2016 Vladimir Didenko <cow@altlinux.org> 1.10.0-alt1
- New version.
- Merge devel and pkg-devel packages
- add init script for sysvinit

* Wed Nov 25 2015 Vladimir Didenko <cow@altlinux.org> 1.9.1-alt1
- New version.

* Fri Nov 6 2015 Vladimir Didenko <cow@altlinux.org> 1.9.0-alt1
- New version.

* Tue Oct 13 2015 Vladimir Didenko <cow@altlinux.org> 1.8.3-alt1
- New version.
- Return CAP_AUDIT_READ since std-def kernel supports it now
- Fix build with golang 1.5

* Mon Aug 24 2015 Vladimir Didenko <cow@altlinux.org> 1.8.1-alt1
- New version.

* Fri May 08 2015 Evgeny Sinelnikov <sin@altlinux.ru> 1.6.1-alt1
- Update to new version with security updates
 + Fix read/write /proc paths (CVE-2015-3630)
 + Prohibit VOLUME /proc and VOLUME / (CVE-2015-3631)
 + Fix opening of file-descriptor 1 (CVE-2015-3627)
 + Fix symlink traversal on container respawn allowing
   local privilege escalation (CVE-2015-3629)
 + Prohibit mount of /sys

* Sat Apr 18 2015 Evgeny Sinelnikov <sin@altlinux.ru> 1.6.0-alt1
- Update to last stable version
- Avoid of using CAP_AUDIT_READ capability for support
  less than 3.16.x kernel versions
- Rename dockerversion to autogen (c40993777f152426ea029)

* Wed Nov 12 2014 Gleb F-Malinovskiy <glebfm@altlinux.org> 1.3.1-alt1
- New version.
- Updated spec to Fedora 1.3.1-2.

* Mon Sep 15 2014 Gleb F-Malinovskiy <glebfm@altlinux.org> 1.2.0-alt1
- New version.

* Wed Aug 13 2014 Gleb F-Malinovskiy <glebfm@altlinux.org> 1.1.2-alt1
- New version.

* Thu Jun 19 2014 Gleb F-Malinovskiy <glebfm@altlinux.org> 1.0.0-alt2
- Dropped %%_datadir/vim/vimfiles/{doc,ftdetect,syntax}.

* Wed Jun 11 2014 Gleb F-Malinovskiy <glebfm@altlinux.org> 1.0.0-alt1
- New version.

* Mon May 12 2014 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.11.1-alt1
- New version.

* Wed Apr 23 2014 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.10.0-alt2
- %%post: restored creation of docker group.

* Tue Apr 22 2014 Gleb F-Malinovskiy <glebfm@altlinux.org> 0.10.0-alt1
- New version.

* Mon Jan 06 2014 Slava Dubrovskiy <dubrsl@altlinux.org> 0.7.3-alt1
- New version

* Sat Dec 28 2013 Slava Dubrovskiy <dubrsl@altlinux.org> 0.7.2-alt1
- New version

* Tue Nov 26 2013 Slava Dubrovskiy <dubrsl@altlinux.org> 0.7.0-alt1
- Release

* Mon Nov 25 2013 Slava Dubrovskiy <dubrsl@altlinux.org> 0.7-alt3.rc7
- New RC

* Sat Oct 19 2013 Slava Dubrovskiy <dubrsl@altlinux.org> 0.7-alt3.rc4
- New RC

* Fri Oct 11 2013 Slava Dubrovskiy <dubrsl@altlinux.org> 0.7-alt2.rc3
- Update up to upstream/v0.7-rc3 branch
- Add ExclusiveArch: x86_64
- Build docker-init statically

* Wed Oct 09 2013 Slava Dubrovskiy <dubrsl@altlinux.org> 0.7-alt1.rc3
- Build for ALT
