Name: portainer-agent
Version: 2.45.6
Release: alt1

Summary: Agent for portainer

License: Zlib
Group: System/Configuration/Other
URL: https://www.portainer.io
VCS: https://github.com/portainer/agent

# Source-url: https://github.com/portainer/agent/archive/%version/%name-%version.tar.gz
Source: %name-%version.tar
# go mod vendor -o ../vendor
Source1: vendor.tar
Patch: %name-%version-%release.patch

BuildRequires(pre): golang
BuildRequires: rpm-build-golang /proc
%description
%summary.

%prep
%setup -a1
%patch -p1

%build
go build -x \
   -mod=vendor \
   -buildmode=pie \
   -trimpath \
   --installsuffix cgo \
   --ldflags="-s" \
   -o dist/agent ./cmd/agent/

%install
install -Dm755 dist/agent %buildroot%_bindir/portainer-agent

%files
%doc LICENSE README.md
%_bindir/portainer-agent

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

* Thu Jun 25 2026 Leontiy Volodin <lvol@altlinux.org> 2.39.4-alt1
- New LTS version 2.39.4.

* Thu Jun 04 2026 Leontiy Volodin <lvol@altlinux.org> 2.39.3-alt1
- New LTS version 2.39.3 (Fixes: CVE-2026-3416, CVE-2026-33762,
  GHSA-3xc5-wrhm-f963, GHSA-pmwq-pjrm-6p5r, CVE-2026-27141,
  CVE-2026-33814, CVE-2026-39830, ).

* Thu May 07 2026 Leontiy Volodin <lvol@altlinux.org> 2.39.2-alt1
- New LTS version 2.39.2.

* Mon Mar 23 2026 Leontiy Volodin <lvol@altlinux.org> 2.39.1-alt1
- New LTS version 2.39.1 (Fixes: CVE-2026-33186, GO-2026-4394,
  GO-2026-4473, GO-2026-4550).

* Thu Feb 26 2026 Leontiy Volodin <lvol@altlinux.org> 2.39.0-alt1
- New LTS version 2.39.0.

* Thu Feb 12 2026 Leontiy Volodin <lvol@altlinux.org> 2.33.7-alt1
- New LTS version 2.33.7 (Fixes: CVE-2025-47914, CVE-2025-58181,
  CVE-2025-61726, CVE-2025-68121).

* Tue Dec 16 2025 Leontiy Volodin <lvol@altlinux.org> 2.33.6-alt1
- New LTS version 2.33.6 (Fixes: CVE-2025-62725, CVE-2025-47906,
  CVE-2025-47910, CVE-2025-47913, CVE-2024-25621).

* Tue Sep 30 2025 Leontiy Volodin <lvol@altlinux.org> 2.33.2-alt1
- New LTS version 2.33.2.

* Wed Aug 27 2025 Leontiy Volodin <lvol@altlinux.org> 2.33.1-alt1
- New LTS version 2.33.1 (Fixes: GHSA-2464-8j7c-4cjm).

* Wed Aug 20 2025 Leontiy Volodin <lvol@altlinux.org> 2.33.0-alt1
- New LTS version 2.33.0 (Fixes: CVE-2025-54388, CVE-2025-8556,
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
- Initial build for ALT Sisyphus (for portainer).


