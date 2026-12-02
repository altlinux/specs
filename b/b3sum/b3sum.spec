%def_without benchmark

Name:     b3sum
Version:  1.8.9
Release:  alt1

Summary:  A command line utility for calculating BLAKE3 hashes
License:  Apache-2.0
Group:    Development/Tools
Url:      https://github.com/BLAKE3-team/BLAKE3

Packager: Mikhail Gordeev <obirvalger@altlinux.org>

Source:   %name-%version.tar
Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-build-rust
BuildRequires: /proc
%if_with benchmark
BuildRequires: hyperfine
%endif

%description
A command line utility for calculating BLAKE3 hashes, similar to Coreutils
tools like b2sum or md5sum.

%prep
%setup
%patch -p1

%build
cd b3sum
export RUSTFLAGS="${RUSTFLAGS} -g"
%ifarch %arm
cargo build --release %{?_smp_mflags} --offline --features neon
%else
cargo build --release %{?_smp_mflags} --offline
%endif

%install
cd b3sum
install -Dm 755 target/release/%name %buildroot%_bindir/%name

%check
cd b3sum
cargo test --release --no-fail-fast
%if_with benchmark
SIZE="$(numfmt --from=iec 10G)"
head -"$SIZE"c /dev/zero > /tmp/zero
hyperfine --style basic --warmup 3 \
    "sh -c 'head -c $SIZE /dev/zero | %buildroot%_bindir/b3sum'" \
    "sh -c 'head -c $SIZE /dev/zero | b2sum'" \
    "sh -c 'head -c $SIZE /dev/zero | md5sum'" \
    "sh -c 'head -c $SIZE /dev/zero | sha256sum'" \
    #
%endif

%files
%_bindir/*
%doc *.md

%changelog
* Wed Dec 02 2026 Mikhail Gordeev <obirvalger@altlinux.org> 1.8.9-alt1
- new version 1.8.9

* Fri Nov 27 2026 Mikhail Gordeev <obirvalger@altlinux.org> 1.8.8-alt1
- new version 1.8.8

* Mon Aug 24 2026 Mikhail Gordeev <obirvalger@altlinux.org> 1.8.7-alt1
- new version 1.8.7

* Mon Aug 10 2026 Mikhail Gordeev <obirvalger@altlinux.org> 1.8.6-alt1
- new version 1.8.6

* Mon Apr 27 2026 Mikhail Gordeev <obirvalger@altlinux.org> 1.8.5-alt1
- new version 1.8.5

* Thu Apr 23 2026 Mikhail Gordeev <obirvalger@altlinux.org> 1.8.4-alt1
- new version 1.8.4

* Mon Jan 12 2026 Mikhail Gordeev <obirvalger@altlinux.org> 1.8.3-alt1
- new version 1.8.3

* Mon Apr 21 2025 Mikhail Gordeev <obirvalger@altlinux.org> 1.8.2-alt1
- new version 1.8.2

* Mon Apr 14 2025 Mikhail Gordeev <obirvalger@altlinux.org> 1.8.1-alt1
- new version 1.8.1

* Fri Feb 28 2025 Mikhail Gordeev <obirvalger@altlinux.org> 1.6.1-alt1
- new version 1.6.1

* Tue Feb 18 2025 Mikhail Gordeev <obirvalger@altlinux.org> 1.6.0-alt1
- new version 1.6.0

* Thu Nov 28 2024 Mikhail Gordeev <obirvalger@altlinux.org> 1.5.5-alt1
- new version 1.5.5

* Tue Aug 20 2024 Mikhail Gordeev <obirvalger@altlinux.org> 1.5.4-alt1
- new version 1.5.4

* Mon Jul 15 2024 Mikhail Gordeev <obirvalger@altlinux.org> 1.5.3-alt1
- new version 1.5.3

* Thu Mar 14 2024 Mikhail Gordeev <obirvalger@altlinux.org> 1.5.1-alt1
- new version 1.5.1

* Mon Sep 25 2023 Mikhail Gordeev <obirvalger@altlinux.org> 1.5.0-alt1
- new version 1.5.0

* Fri Jul 07 2023 Mikhail Gordeev <obirvalger@altlinux.org> 1.4.1-alt1
- 1.4.1

* Tue Jun 13 2023 Mikhail Gordeev <obirvalger@altlinux.org> 1.4.0-alt1
- 1.4.0

* Thu Dec 22 2022 Mikhail Gordeev <obirvalger@altlinux.org> 1.3.3-alt1
- new version 1.3.3

* Fri Aug 26 2022 Mikhail Gordeev <obirvalger@altlinux.org> 1.3.1-alt1
- new version 1.3.1

* Mon Nov 08 2021 Mikhail Gordeev <obirvalger@altlinux.org> 1.2.0-alt1
- new version 1.2.0

* Wed Oct 27 2021 Mikhail Gordeev <obirvalger@altlinux.org> 1.1.0-alt1
- new version 1.1.0

* Tue Aug 03 2021 Mikhail Gordeev <obirvalger@altlinux.org> 1.0.0-alt2
- Remove ExclusiveArch

* Mon Aug 02 2021 Mikhail Gordeev <obirvalger@altlinux.org> 1.0.0-alt1
- Initial build for Sisyphus
