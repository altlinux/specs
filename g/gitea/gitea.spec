%global import_path gitea.dev

%global _unpackaged_files_terminate_build 1
%def_enable tarball

Name:    gitea
Version: 28.5.0
Release: alt1

Summary: Git with a cup of tea, painless self-hosted git service

License: MIT
Group:   Development/Other
Url:     https://gitea.io

# https://github.com/go-gitea/gitea
Source: %name-%version.tar

Source2: gitea.service
Source3: gitea.service.d.conf
Source4: README.ALT

%if_disabled tarball
Patch1: %name-%version.patch
%endif
Patch2: ALT_config.patch
Patch3: disable-strip.patch

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang golang >= 1.27.5
%if_disabled tarball
BuildRequires: npm >= 6.13.6-alt2 node >= 18.0.0 esbuild node-gyp go-bindata
%endif
BuildRequires: libpam-devel
BuildRequires: /proc

Requires: git-core

%description
The goal of this project is to make the easiest, fastest, and most painless way
of setting up a self-hosted Git service. It is similar to GitHub, Bitbucket,
and Gitlab. Gitea is a fork of Gogs.

%prep
# build the JavaScript and CSS files
# $ npm install
# $ rm -f node_modules/esbuild/bin/esbuild
# $ rm -rf node_modules/esbuild-linux*
# $ git add -f node_modules
# $ git commit -n --no-post-rewrite -m "add node js modules"
# $ go mod vendor
# $ git add -f vendor
# $ git commit -n --no-post-rewrite -m "add go modules by go mod vendor"

%setup
%if_disabled tarball
%patch1 -p1
mkdir -p node_modules/esbuild/bin
ln -s %_bindir/esbuild node_modules/esbuild/bin/esbuild
%else
%patch3 -p1
%endif
%patch2 -p1

%build
export BUILDDIR="$PWD/.gopath"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"
export LDFLAGS="-X %import_path/modules/setting.CustomConf=%_sysconfdir/%name/app.ini \
                -X %import_path/modules/setting.CustomPath=%_localstatedir/%name/custom \
                -X %import_path/modules/setting.AppWorkPath=%_localstatedir/%name"

# glibc < 2.34 (p10) hides RTLD_NEXT in <dlfcn.h> behind __USE_GNU, and
# msteinert/pam builds with -std=c99, so cgo fails to resolve C.RTLD_NEXT.
# Passing CGO_CFLAGS on the make command line overrides the "?=" default
# in Gitea's Makefile; keep "go env CGO_CFLAGS" so -O2 -g are not lost.
TAGS="bindata timetzdata sqlite_mattn sqlite_unlock_notify pam" GITEA_VERSION=%version \
%make CGO_CFLAGS="$(go env CGO_CFLAGS) -D_GNU_SOURCE" all

%install
mkdir -p %buildroot%_localstatedir/%name
mkdir -p %buildroot%_logdir/%name
install -Dm 0755 %name %buildroot%_bindir/%name
install -Dm 0644 %SOURCE2 %buildroot%_unitdir/%name.service
mkdir -p %buildroot%_sysconfdir/systemd/system/gitea.service.d
install -Dm 0644 %SOURCE3 %buildroot%_sysconfdir/systemd/system/gitea.service.d/port.conf
install -Dm 0660 custom/conf/app.example.ini %buildroot%_sysconfdir/%name/app.ini

mkdir -p %buildroot%_docdir/%name
install -Dm 0644 custom/conf/app.example.ini %buildroot%_docdir/%name/default-app.ini
install -Dm 0644 %SOURCE4 %buildroot%_docdir/%name/

# install docs
mkdir -p %buildroot%_man1dir
%buildroot%_bindir/%name docs --man > %buildroot%_man1dir/%name.1

# install completions
mkdir -p %buildroot%_datadir/{bash-completion/completions,fish/vendor_completions.d,zsh/site-functions}
%buildroot%_bindir/%name completion bash > %buildroot%_datadir/bash-completion/completions/%name
%buildroot%_bindir/%name completion fish > %buildroot%_datadir/fish/vendor_completions.d/%name.fish
%buildroot%_bindir/%name completion zsh  > %buildroot%_datadir/zsh/site-functions/_%name

%pre
groupadd -r -f %name 2>/dev/null ||:
useradd -r -g %name -c 'Gitea daemon' \
        -s /bin/bash  -d %_localstatedir/%name %name 2>/dev/null ||:

%post
%post_systemd %name.service

%preun
%preun_systemd %name.service

%files
%doc *.md
%_docdir/%name
%_bindir/%name
%dir %attr(0750,%name,%name) %_localstatedir/%name
%dir %attr(0770,root,%name) %_logdir/%name
%dir %_sysconfdir/%name
%config(noreplace) %attr(0660,root,%name) %_sysconfdir/%name/app.ini
%dir %_sysconfdir/systemd/system/gitea.service.d
%config(noreplace) %_sysconfdir/systemd/system/gitea.service.d/port.conf
%_unitdir/%name.service
%_man1dir/*
%_datadir/bash-completion/completions/gitea
%_datadir/fish/vendor_completions.d/gitea.fish
%_datadir/zsh/site-functions/_gitea

%changelog
* Tue Dec 29 2026 Alexey Shabalin <shaba@altlinux.org> 28.5.0-alt1
- 28.5.0 (Fixes: CVE-2026-21390, CVE-2026-72504, CVE-2026-78035,
  CVE-2026-154985, CVE-2026-154311, CVE-2026-152618, CVE-2026-154288,
  CVE-2026-151447, CVE-2026-150502, CVE-2026-120728, CVE-2026-142019,
  CVE-2026-154208, CVE-2026-149192, CVE-2026-155485, CVE-2026-154305,
  CVE-2026-154986, CVE-2026-152179, CVE-2026-155477, CVE-2026-154261,
  CVE-2026-154282, CVE-2026-154316, CVE-2026-154332).

* Fri Dec 11 2026 Alexey Shabalin <shaba@altlinux.org> 28.4.0-alt2
- Rebuild: alt1 mislabeled 28.1.0 as 28.4.0; this build has the real 28.4.0.
- Build with the mattn sqlite driver.

* Fri Dec 11 2026 Alexey Shabalin <shaba@altlinux.org> 28.4.0-alt1
- 28.4.0 (Fixes: CVE-2026-107686, CVE-2026-107618, CVE-2026-110311,
  CVE-2026-97204, CVE-2026-110494, CVE-2026-105964, CVE-2026-105661,
  CVE-2026-109553, CVE-2026-104627, CVE-2026-118389, CVE-2026-113429,
  CVE-2026-116296, CVE-2026-112887, CVE-2026-119533, CVE-2026-118394,
  CVE-2026-119627, CVE-2026-118504, CVE-2026-114199, CVE-2026-117649,
  CVE-2026-117677, CVE-2026-118395, CVE-2026-117646, CVE-2026-119441,
  CVE-2026-117635, CVE-2026-116289, CVE-2026-120263, CVE-2026-117685,
  CVE-2026-119625, CVE-2026-123006, CVE-2026-125423, CVE-2026-120725,
  CVE-2026-128365, CVE-2026-120991, CVE-2026-129337, CVE-2026-125617,
  CVE-2026-126338, CVE-2026-128359, CVE-2026-123065, CVE-2026-123638,
  CVE-2026-118535, CVE-2026-123009, CVE-2026-123002, CVE-2026-129525).

* Mon Oct 12 2026 Alexey Shabalin <shaba@altlinux.org> 28.1.0-alt1
- 28.1.0 (Fixes: CVE-2026-105268, CVE-2026-105267, CVE-2026-104633,
  CVE-2026-104632, CVE-2026-104626, CVE-2026-103670, CVE-2026-103667,
  CVE-2026-103059, CVE-2026-101023, CVE-2026-97208, CVE-2026-96399,
  CVE-2026-94205, CVE-2026-89182, CVE-2026-86684, CVE-2026-79960).

* Thu Sep 03 2026 Alexey Shabalin <shaba@altlinux.org> 1.27.3-alt1
- 1.27.3 (Fixes: CVE-2026-60010, CVE-2026-60018, CVE-2026-60021,
  CVE-2026-62925, CVE-2026-63021, CVE-2026-63792, CVE-2026-66849,
  CVE-2026-66853, CVE-2026-66874, CVE-2026-66877, CVE-2026-67577,
  CVE-2026-68957, CVE-2026-68964, CVE-2026-78433).
- Pass -D_GNU_SOURCE via CGO_CFLAGS so msteinert/pam (C.RTLD_NEXT) builds
  on glibc < 2.34 (upstream PR #35 not merged yet).

* Thu Aug 27 2026 Alexey Shabalin <shaba@altlinux.org> 1.27.2-alt1
- sqlite driver switched to modernc (new upstream default).
- 1.27.2 (Fixes: CVE-2026-60008, CVE-2026-73278, CVE-2026-73535,
  CVE-2026-73539, CVE-2026-73800, CVE-2026-73804, CVE-2026-73814,
  CVE-2026-59774, CVE-2026-60004, CVE-2026-23603, CVE-2026-25946,
  CVE-2026-42931, CVE-2026-50105, CVE-2026-54481, CVE-2026-55982,
  CVE-2026-55984, CVE-2026-55986, CVE-2026-55987, CVE-2026-56443,
  CVE-2026-56654, CVE-2026-56657, CVE-2026-56750, CVE-2026-56755,
  CVE-2026-57886, CVE-2026-57894, CVE-2026-57897, CVE-2026-58314,
  CVE-2026-58416, CVE-2026-58417, CVE-2026-58420, CVE-2026-58425,
  CVE-2026-58427, CVE-2026-58428, CVE-2026-58429, CVE-2026-58431,
  CVE-2026-58432, CVE-2026-58433, CVE-2026-58434, CVE-2026-58435,
  CVE-2026-58436, CVE-2026-58437, CVE-2026-58438, CVE-2026-58439,
  CVE-2026-58440, CVE-2026-58441, CVE-2026-58442, CVE-2026-58443,
  CVE-2026-58444, CVE-2026-58445, CVE-2026-58507, CVE-2026-58508,
  CVE-2026-58510, CVE-2026-58511, CVE-2026-59763, CVE-2026-59765,
  CVE-2026-59766, CVE-2026-58422, CVE-2026-20779, CVE-2026-20896,
  CVE-2026-22874, CVE-2026-24451, CVE-2026-25038, CVE-2026-27761,
  CVE-2026-27775, CVE-2026-28740, CVE-2026-58418, CVE-2026-58419,
  CVE-2026-58421, CVE-2026-58423, CVE-2026-58424).

* Thu May 21 2026 Alexey Shabalin <shaba@altlinux.org> 1.26.2-alt1
- 1.26.2 (Fixes: CVE-2026-20706, CVE-2026-24791, CVE-2026-25714,
  CVE-2026-26231, CVE-2026-27771, CVE-2026-27783, CVE-2026-28699,
  CVE-2026-28744, CVE-2026-58426).

* Wed Feb 11 2026 Alexey Shabalin <shaba@altlinux.org> 1.25.4-alt1
- 1.25.4 (Fixes: CVE-2026-20736, CVE-2026-20750, CVE-2026-20883,
  CVE-2026-20904, CVE-2026-20888, CVE-2026-20912, CVE-2026-20897,
  CVE-2026-0798, CVE-2026-20800).

* Wed Jan 07 2026 Alexey Shabalin <shaba@altlinux.org> 1.25.3-alt1
- 1.25.3 (Fixes: CVE-2025-69413).

* Tue Sep 02 2025 Alexey Shabalin <shaba@altlinux.org> 1.24.5-alt1
- 1.24.5.

* Thu Jun 19 2025 Aleksandr Gamzin <gamzin@altlinux.org> 1.24.0-alt2
- Fix bug in new patch file.

* Tue Jun 17 2025 Aleksandr Gamzin <gamzin@altlinux.org> 1.24.0-alt1
- 1.24.0.
- New patch file beacause of changes in app.example.ini.
- Change post and preun to systemd.

* Wed Apr 02 2025 Aleksandr Gamzin <gamzin@altlinux.org> 1.23.6-alt1
- 1.23.6.

* Thu Mar 13 2025 Aleksandr Gamzin <gamzin@altlinux.org> 1.23.5-alt1
- 1.23.5.

* Thu Feb 13 2025 Alexey Shabalin <shaba@altlinux.org> 1.23.3-alt1
- 1.23.3.

* Mon Jan 13 2025 Alexey Shabalin <shaba@altlinux.org> 1.23.1-alt1
- 1.23.1.

* Tue Dec 03 2024 Alexey Shabalin <shaba@altlinux.org> 1.22.4-alt1
- 1.22.4

* Fri Oct 25 2024 Alexey Shabalin <shaba@altlinux.org> 1.22.3-alt1
- 1.22.3

* Thu Sep 05 2024 Alexey Shabalin <shaba@altlinux.org> 1.22.2-alt1
- 1.22.2

* Mon Jul 08 2024 Alexey Shabalin <shaba@altlinux.org> 1.22.1-alt1
- 1.22.1

* Tue May 28 2024 Alexey Shabalin <shaba@altlinux.org> 1.22.0-alt1
- 1.22.0

* Wed Apr 17 2024 Alexey Shabalin <shaba@altlinux.org> 1.21.11-alt1
- 1.21.11

* Wed Mar 27 2024 Alexey Shabalin <shaba@altlinux.org> 1.21.10-alt1
- 1.21.10

* Tue Mar 19 2024 Alexey Shabalin <shaba@altlinux.org> 1.21.8-alt1
- 1.21.8

* Sat Mar 02 2024 Alexey Shabalin <shaba@altlinux.org> 1.21.7-alt1
- 1.21.7

* Mon Feb 05 2024 Alexey Shabalin <shaba@altlinux.org> 1.21.5-alt1
- 1.21.5

* Tue Jan 09 2024 Alexey Shabalin <shaba@altlinux.org> 1.21.3-alt1
- 1.21.3

* Fri Dec 15 2023 Alexey Shabalin <shaba@altlinux.org> 1.21.2-alt1
- 1.21.2

* Thu Nov 16 2023 Alexey Shabalin <shaba@altlinux.org> 1.21.0-alt1
- 1.21.0

* Fri Oct 06 2023 Alexey Shabalin <shaba@altlinux.org> 1.20.5-alt1
- 1.20.5

* Mon Sep 11 2023 Alexey Shabalin <shaba@altlinux.org> 1.20.4-alt1
- 1.20.4

* Fri Aug 04 2023 Alexey Shabalin <shaba@altlinux.org> 1.20.2-alt1
- 1.20.2

* Thu Jul 27 2023 Alexey Shabalin <shaba@altlinux.org> 1.20.1-alt1
- 1.20.1

* Mon Jul 10 2023 Alexey Shabalin <shaba@altlinux.org> 1.19.4-alt1
- 1.19.4

* Fri May 05 2023 Alexey Shabalin <shaba@altlinux.org> 1.19.3-alt1
- 1.19.3

* Tue Mar 28 2023 Alexey Shabalin <shaba@altlinux.org> 1.19.0-alt1
- 1.19.0

* Mon Jan 23 2023 Alexey Shabalin <shaba@altlinux.org> 1.18.2-alt1
- 1.18.2

* Wed Oct 19 2022 Alexey Shabalin <shaba@altlinux.org> 1.17.3-alt1
- Build new version (Fixes: CVE-2022-42968).

* Mon Sep 26 2022 Alexey Shabalin <shaba@altlinux.org> 1.17.2-alt1
- Build new version.

* Mon Sep 05 2022 Alexey Shabalin <shaba@altlinux.org> 1.17.1-alt1
- Build new version.

* Thu Jul 28 2022 Alexey Shabalin <shaba@altlinux.org> 1.16.9-alt1
- Build new version (Fixes: CVE-2022-38183, CVE-2022-1928).

* Mon May 02 2022 Alexey Shabalin <shaba@altlinux.org> 1.16.7-alt1
- Build new version (Fixes: CVE-2022-30781).

* Sat Apr 23 2022 Alexey Shabalin <shaba@altlinux.org> 1.16.6-alt1
- Build new version (Fixes: CVE-2022-30781, CVE-2022-1058, CVE-2022-0905).
- Build from src tarball.
- Add man page.

* Wed Mar 02 2022 Alexey Shabalin <shaba@altlinux.org> 1.16.2-alt1
- Build new version.

* Sat Jan 22 2022 Alexey Shabalin <shaba@altlinux.org> 1.15.10-alt1
- Build new version.

* Tue Dec 14 2021 Alexey Shabalin <shaba@altlinux.org> 1.15.7-alt1
- 1.15.7 (Fixes: CVE-2021-45330)

* Sun Oct 31 2021 Alexey Shabalin <shaba@altlinux.org> 1.15.6-alt1
- Build new version.

* Fri Jul 30 2021 Alexey Shabalin <shaba@altlinux.org> 1.14.5-alt1
- Build new version.

* Fri Jul 02 2021 Alexey Shabalin <shaba@altlinux.org> 1.14.3-alt1
- Build new version.

* Fri May 28 2021 Alexey Shabalin <shaba@altlinux.org> 1.14.2-alt1
- Build new version.

* Wed Apr 07 2021 Alexey Shabalin <shaba@altlinux.org> 1.13.7-alt1
- Build new version (Fixes: CVE-2021-3382, CVE-2021-29134).

* Fri Dec 11 2020 Alexey Shabalin <shaba@altlinux.org> 1.12.6-alt1
- Build new version (Fixes: CVE-2021-28378, CVE-2020-28991).

* Thu Oct 29 2020 Alexey Shabalin <shaba@altlinux.org> 1.12.5-alt1
- Build new version (Fixes: CVE-2020-14144).

* Fri Sep 25 2020 Alexey Shabalin <shaba@altlinux.org> 1.12.4-alt1
- Build new version.

* Mon Aug 03 2020 Alexey Shabalin <shaba@altlinux.org> 1.12.3-alt1
- Build new version.

* Thu Jun 25 2020 Alexey Shabalin <shaba@altlinux.org> 1.12.1-alt1
- Build new version.

* Fri May 29 2020 Alexey Shabalin <shaba@altlinux.org> 1.11.5-alt1
- Build new version (Fixes: CVE-2020-13246).

* Mon Apr 27 2020 Alexey Shabalin <shaba@altlinux.org> 1.11.4-alt2
- update nodejs modules

* Thu Apr 02 2020 Alexey Shabalin <shaba@altlinux.org> 1.11.4-alt1
- Build new version (Fixes: CVE-2021-45327).

* Wed Feb 19 2020 Alexey Shabalin <shaba@altlinux.org> 1.11.1-alt1
- Build new version.

* Tue Feb 11 2020 Grigory Ustinov <grenka@altlinux.org> 1.11.0-alt1
- Build new version.

* Mon Jan 20 2020 Grigory Ustinov <grenka@altlinux.org> 1.10.3-alt1
- Build new version.

* Tue Jan 07 2020 Grigory Ustinov <grenka@altlinux.org> 1.10.2-alt1
- Build new version.

* Mon Dec 09 2019 Grigory Ustinov <grenka@altlinux.org> 1.10.1-alt1
- Build new version.
- Change building scheme.

* Tue Oct 22 2019 Grigory Ustinov <grenka@altlinux.org> 1.9.4-alt3
- Fix perms on /var/lib/gitea.

* Mon Oct 14 2019 Alexey Shabalin <shaba@altlinux.org> 1.9.4-alt2
- Update spec:
  + disable find debuginfo files
  + %%systemd_unitdir -> %%_unitdir
  + fixed perm /lib/systemd/system/gitea.service
  + fixed perm /etc/systemd/system/gitea.service.d/port.conf
  + fixed perm /var/lib/gitea
  + fixed perm /var/log/gitea
  + add %%preun
  + add comment option to adduser in %%pre

* Mon Oct 14 2019 Grigory Ustinov <grenka@altlinux.org> 1.9.4-alt1
- Build new version.

* Wed Sep 11 2019 Grigory Ustinov <grenka@altlinux.org> 1.9.3-alt1
- Build new version.

* Fri Aug 23 2019 Grigory Ustinov <grenka@altlinux.org> 1.9.2-alt1
- Build new version.
- Add post section.
- Updated config-updater for new building scheme.

* Wed Jul 31 2019 Grigory Ustinov <grenka@altlinux.org> 1.9.0-alt1
- new version 1.9.0
- Changed config file.
- Changed building scheme (thx to obirvalger@).

* Tue Jun 18 2019 Grigory Ustinov <grenka@altlinux.org> 1.8.3-alt1
- new version 1.8.3

* Thu May 30 2019 Grigory Ustinov <grenka@altlinux.org> 1.8.2-alt1
- new version 1.8.2

* Mon May 13 2019 Grigory Ustinov <grenka@altlinux.org> 1.8.1-alt1
- Build new version.
- Changed config file.

* Tue Apr 23 2019 Grigory Ustinov <grenka@altlinux.org> 1.8.0-alt1
- Build new version.
- Changed config file.

* Mon Apr 15 2019 Grigory Ustinov <grenka@altlinux.org> 1.7.6-alt1
- Build new version.

* Thu Mar 28 2019 Grigory Ustinov <grenka@altlinux.org> 1.7.5-alt1
- Build new version.

* Tue Mar 19 2019 Grigory Ustinov <grenka@altlinux.org> 1.7.4-alt1
- Build new version.

* Mon Mar 04 2019 Grigory Ustinov <grenka@altlinux.org> 1.7.3-alt1
- Build new version.

* Fri Feb 15 2019 Grigory Ustinov <grenka@altlinux.org> 1.7.2-alt1
- Build new version.

* Fri Feb 08 2019 Mikhail Gordeev <obirvalger@altlinux.org> 1.7.1-alt3
- Fix ownership of catalogs
- Fix showing version

* Mon Feb 04 2019 Grigory Ustinov <grenka@altlinux.org> 1.7.1-alt2
- Change user _gitea to gitea.

* Fri Feb 01 2019 Grigory Ustinov <grenka@altlinux.org> 1.7.1-alt1
- Build new version.

* Wed Jan 30 2019 Grigory Ustinov <grenka@altlinux.org> 1.7.0-alt1
- Build new version.

* Mon Jan 28 2019 Mikhail Gordeev <obirvalger@altlinux.org> 1.6.4-alt1
- Initial build for Sisyphus
