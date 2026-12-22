Name: portainer
Version: 2.45.6
Release: alt1

Summary: A lightweight docker management UI

License: Zlib
Group: System/Configuration/Other
URL: https://www.portainer.io
VCS: https://github.com/portainer/portainer

# Source-url: https://github.com/portainer/portainer/archive/%version/%name-%version.tar.gz
Source: %name-%version.tar
# go mod vendor -o ../vendor
Source1: vendor.tar
#Source2-url: https://github.com/portainer/portainer/releases/download/%version/portainer-%{version}-linux-amd64.tar.gz
Source2: %name-amd64.tar
#Source3-url: https://github.com/portainer/portainer/releases/download/%version/portainer-%{version}-linux-arm64.tar.gz
Source3: %name-arm64.tar
Source4: portainer.desktop
Source5: portainer.png
Source6: portainer.service
Patch: %name-%version-%release.patch

ExclusiveArch: x86_64 aarch64 loongarch64 riscv64

BuildRequires(pre): golang
BuildRequires: rpm-build-golang /proc

Requires: docker-compose-v2

# The specified file is in docker-compose-v2 but it is not detected.
%filter_from_requires \/usr\/lib\/docker\/cli-plugins\/docker-compose/d

%define gover %(rpmquery --qf '%%{VERSION}' golang)

%description
%summary.

%prep
%setup -a1
# use portainer/public from x86_64 release on loongarch64 and riscv64
%ifarch x86_64 loongarch64 riscv64
    tar -xf %SOURCE2
%endif
%ifarch aarch64
    tar -xf %SOURCE3
%endif
%patch -p1

%build
go build -x \
   -mod=vendor \
   -buildmode=pie \
   -trimpath \
   --installsuffix cgo \
   --ldflags="-s -X 'github.com/portainer/liblicense.LicenseServerBaseURL=https://api.portainer.io' \
   -X 'github.com/portainer/portainer/pkg/build.BuildNumber=%release' \
   -X 'github.com/portainer/portainer/pkg/build.GitCommit=1036679ff41d5899c7ea7bbb86ec2c2fbbb901a9' \
   -X 'github.com/portainer/portainer/pkg/build.GoVersion=%gover'" \
   -o "bin/portainer" ./api/cmd/portainer

%install
install -Dm755 bin/portainer %buildroot%_bindir/portainer

mkdir -p %buildroot%_datadir/portainer
cp -rip portainer/public %buildroot%_datadir/portainer/public

install -Dm644 %SOURCE5 %buildroot%_iconsdir/hicolor/scalable/apps/portainer.png
install -Dm644 %SOURCE4 %buildroot%_desktopdir/portainer.desktop
install -Dm644 %SOURCE6 %buildroot%_unitdir/portainer.service

ln -s %_libexecdir/docker/cli-plugins/docker-compose %buildroot%_datadir/portainer/docker-compose
ln -s %_bindir/docker %buildroot%_datadir/portainer/docker

mkdir -p %buildroot%_localstatedir/portainer/

%pre
getent group portainer >/dev/null || groupadd -r portainer
getent passwd portainer >/dev/null || \
    useradd -r -g portainer -d %_localstatedir/portainer -s /sbin/nologin \
    -c "portainer user" portainer
exit 0

%post
%post_service portainer.service

%preun
%preun_service portainer.service

%files
%doc LICENSE README.md
%_bindir/portainer
%_unitdir/portainer.service
%_desktopdir/portainer.desktop
%_datadir/portainer/
%_iconsdir/hicolor/scalable/apps/portainer.png
%attr(700,portainer,portainer) %dir %_localstatedir/portainer/

%changelog
* Tue Dec 22 2026 Leontiy Volodin <lvol@altlinux.org> 2.45.6-alt1
- New LTS version 2.45.6 (Fixes: CVE-2026-97044, CVE-2026-97047,
  CVE-2026-97048, CVE-2026-97049, CVE-2026-97053, CVE-2026-97044,
  CVE-2026-97047, CVE-2026-85280, GO-2026-5932).

* Thu Dec 10 2026 Leontiy Volodin <lvol@altlinux.org> 2.45.5-alt1
- New LTS version 2.45.5 (Fixes: CVE-2026-56857, CVE-2026-56866,
  CVE-2026-78659, CVE-2026-78660, CVE-2026-78667, CVE-2026-78669,
  CVE-2026-94439, CVE-2026-94440, CVE-2026-97031, CVE-2026-97032,
  CVE-2026-78661, CVE-2026-97045, CVE-2026-97054, CVE-2026-111943,
  CVE-2026-107493, CVE-2026-107494, CVE-2026-107496, CVE-2026-121482,
  CVE-2026-124709, CVE-2026-84786, CVE-2026-88823, CVE-2026-95691,
  CVE-2026-95692, CVE-2026-120666, CVE-2026-84785, CVE-2026-88822,
  CVE-2026-95837, CVE-2026-95839, CVE-2026-53493, CVE-2026-53495,
  CVE-2026-95838, CVE-2026-78661, CVE-2026-97045, CVE-2026-116591,
  CVE-2026-53493, CVE-2026-53495, CVE-2026-95838, CVE-2026-61801,
  CVE-2026-128085, CVE-2026-128086, CVE-2026-81870, CVE-2026-97054).

* Fri Nov 20 2026 Leontiy Volodin <lvol@altlinux.org> 2.45.4-alt1
- New LTS version 2.45.4.

* Fri Oct 23 2026 Leontiy Volodin <lvol@altlinux.org> 2.45.3-alt1
- New LTS version 2.45.3 (Fixes: CVE-2026-78663, CVE-2026-111943,
  CVE-2026-97032, CVE-2026-97031, CVE-2026-94440, CVE-2026-94439,
  CVE-2026-78669, CVE-2026-78667, CVE-2026-78660, CVE-2026-78659,
  CVE-2026-56866, CVE-2026-94448, CVE-2026-97030, CVE-2026-39821,
  CVE-2026-50163).

* Thu Oct 08 2026 Leontiy Volodin <lvol@altlinux.org> 2.45.2-alt1
- New LTS version 2.45.2 (Fixes: CVE-2026-56865, CVE-2026-56864,
  CVE-2026-56854, CVE-2026-78662, CVE-2026-56855, CVE-2026-84304,
  CVE-2026-39821, CVE-2026-46600, CVE-2026-63073, CVE-2026-75803).

* Mon Sep 14 2026 Leontiy Volodin <lvol@altlinux.org> 2.45.0-alt1
- New LTS version 2.45.0 (Fixes: CVE-2026-44849, CVE-2026-39821,
  CVE-2026-42505, CVE-2026-39822, CVE-2026-56862, CVE-2026-56860,
  CVE-2026-56859, CVE-2026-56858, CVE-2026-56853, CVE-2026-46600,
  CVE-2026-33818, CVE-2026-50163,  CVE-2026-71556, CVE-2026-71557,
  CVE-2026-41178, CVE-2026-11856, CVE-2026-10536, CVE-2026-11564,
  CVE-2026-12064, CVE-2026-11586, CVE-2026-11352, CVE-2026-9547,
  CVE-2026-9546, CVE-2026-9545, CVE-2026-9080, CVE-2026-9079,
  CVE-2026-8932, CVE-2026-8927, CVE-2026-8926, CVE-2026-8925,
  CVE-2026-8924, CVE-2026-8458, CVE-2026-8286, CVE-2026-33630,
  GHSA-259r-337f-4rfw).

* Thu Aug 13 2026 Leontiy Volodin <lvol@altlinux.org> 2.39.6-alt1
- New LTS version 2.39.6 (Fixes: CVE-2026-42505, CVE-2026-39822,
  CVE-2026-71556, CVE-2026-71557, CVE-2026-50163, CVE-2026-41178,
  CVE-2026-46600, CVE-2026-56852, CVE-2026-53488, CVE-2026-47262,
  GHSA-259r-337f-4rfw, GHSA-hrxh-6v49-42gf).

* Tue Jul 14 2026 Leontiy Volodin <lvol@altlinux.org> 2.39.5-alt1
- New LTS version 2.39.5 (Fixes: CVE-2026-53488, CVE-2026-53492,
  CVE-2026-53489, CVE-2026-47262, CVE-2026-50195).
- Discontinued the use of prebuilt binaries in test tasks too.

* Thu Jun 25 2026 Leontiy Volodin <lvol@altlinux.org> 2.39.4-alt2
- Updated go version requirement.

* Thu Jun 25 2026 Leontiy Volodin <lvol@altlinux.org> 2.39.4-alt1
- New LTS version 2.39.4 (Fixes: CVE-2026-45570, CVE-2026-45571,
  GHSA-w5pp-99ch-qj29, CVE-2026-42504, CVE-2026-27145,
  CVE-2026-42499, CVE-2026-39836, CVE-2026-39820,
  CVE-2026-33814, CVE-2026-33811, CVE-2026-39826,
  CVE-2026-39823, CVE-2026-39825, CVE-2026-42507).

* Thu Jun 04 2026 Leontiy Volodin <lvol@altlinux.org> 2.39.3-alt1
- New LTS version 2.39.3 (Fixes: CVE-2026-27141, CVE-2026-33814,
  CVE-2026-39830, CVE-2026-39831, CVE-2026-39832, CVE-2026-39833,
  CVE-2026-39834, CVE-2026-42508, CVE-2026-46595, CVE-2026-33762,
  CVE-2026-34165, GHSA-3xc5-wrhm-f963, GHSA-pmwq-pjrm-6p5r).

* Thu May 07 2026 Leontiy Volodin <lvol@altlinux.org> 2.39.2-alt1
- New LTS version 2.39.2 (Fixes: CVE-2026-35469, CVE-2026-32280,
  CVE-2026-32281, CVE-2026-32283, CVE-2026-32282, CVE-2026-32289,
  CVE-2026-32288, CVE-2026-32285, CVE-2026-39883, CVE-2026-39882,
  GHSA-xmrv-pmrh-hhx2, CVE-2026-32952, CVE-2026-34165, CVE-2026-33762,
  GHSA-3xc5-wrhm-f963, CVE-2026-35206, CVE-2026-31789, CVE-2026-28387,
  CVE-2026-28388, CVE-2026-28390, CVE-2026-31790, CVE-2026-28389,
  CVE-2026-2673, CVE-2026-40200, CVE-2026-6042, CVE-2026-22184,
  CVE-2026-27171).

* Mon Mar 23 2026 Leontiy Volodin <lvol@altlinux.org> 2.39.1-alt1
- New LTS version 2.39.1 (Fixes: CVE-2026-25679, CVE-2026-27142,
  CVE-2026-27139, CVE-2026-24051, CVE-2026-33186, GO-2026-4550,
  GO-2026-4473, GO-2026-4394).

* Thu Feb 26 2026 Leontiy Volodin <lvol@altlinux.org> 2.39.0-alt1
- New LTS version 2.39.0 (Fixes: CVE-2025-15467, GO-2026-4337).

* Thu Feb 12 2026 Leontiy Volodin <lvol@altlinux.org> 2.33.7-alt1
- New LTS version 2.33.7 (Fixes: CVE-2025-61726, CVE-2025-68121).

* Tue Dec 16 2025 Leontiy Volodin <lvol@altlinux.org> 2.33.6-alt1
- New LTS version 2.33.6 (Fixes: CVE-2025-62725, CVE-2025-47906,
  CVE-2025-47910, CVE-2025-47913, CVE-2024-25621, CVE-2025-47914,
  CVE-2025-58181, CVE-2025-47912, CVE-2025-58183, CVE-2025-58185,
  CVE-2025-58186, CVE-2025-58187, CVE-2025-58188, CVE-2025-58189,
  CVE-2025-61723, CVE-2025-61724, CVE-2025-61725).

* Tue Sep 30 2025 Ivan A. Melnikov <iv@altlinux.org> 2.33.2-alt2
- NMU: Build on loongarch64 and riscv64.

* Tue Sep 30 2025 Leontiy Volodin <lvol@altlinux.org> 2.33.2-alt1
- New LTS version 2.33.2 (Fixes: CVE-2025-4676, CVE-2025-47907).

* Wed Aug 27 2025 Leontiy Volodin <lvol@altlinux.org> 2.33.1-alt1
- New LTS version 2.33.1 (Fixes: CVE-2025-22871, CVE-2025-22868,
  CVE-2025-22869, CVE-2025-4673, CVE-2024-45341, CVE-2024-45336,
  CVE-2025-0913, CVE-2024-45338, CVE-2025-22872, CVE-2024-40635,
  CVE-2025-22870, CVE-2025-22866, CVE-2025-54410, GHSA-2464-8j7c-4cjm).

* Wed Aug 20 2025 Leontiy Volodin <lvol@altlinux.org> 2.33.0-alt1
- New LTS version 2.33.0 (Fixes: CVE-2025-55198, CVE-2025-55199,
  CVE-2025-54388, CVE-2020-8552, CVE-2025-8556,
  GHSA-fv92-fjc5-jj9h).

* Thu Jul 24 2025 Leontiy Volodin <lvol@altlinux.org> 2.32.0-alt1
- New version 2.32.0 (Fixes: CVE-2025-53547, CVE-2025-22874,
  CVE-2025-22781).

* Mon Jul 14 2025 Leontiy Volodin <lvol@altlinux.org> 2.31.3-alt1
- New version 2.31.3.

* Fri Jun 27 2025 Leontiy Volodin <lvol@altlinux.org> 2.31.2-alt1
- New version 2.31.2.

* Thu Jun 19 2025 Leontiy Volodin <lvol@altlinux.org> 2.31.1-alt1
- New version 2.31.1.

* Wed Jun 18 2025 Leontiy Volodin <lvol@altlinux.org> 2.31.0-alt1
- New version 2.31.0.
- Fixes:
  + CVE-2025-22871.

* Wed Apr 16 2025 Leontiy Volodin <lvol@altlinux.org> 2.29.0-alt1
- New version 2.29.0.
- Fixes:
  + CVE-2025-22868.
  + CVE-2025-30204.
  + CVE-2025-32386.
  + CVE-2025-32387.

* Thu Mar 20 2025 Leontiy Volodin <lvol@altlinux.org> 2.28.1-alt1
- New version 2.28.1.
- Prevented install conflict between docker-cli and podman-docker.
- Fixes:
  + CVE-2024-45338.
  + CVE-2025-21613.
  + CVE-2024-50338.
  + CVE-2025-22869.

* Wed Mar 19 2025 Leontiy Volodin <lvol@altlinux.org> 2.27.1-alt1
- Initial build for ALT Sisyphus.


