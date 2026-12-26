Name: sidplayfp
Version: 3.2.3
Release: alt1
Summary: SID chip music module player
Group: Sound
License: GPLv2+
Url: https://github.com/libsidplayfp/sidplayfp
Source: https://github.com/libsidplayfp/sidplayfp/archive/refs/tags/v%version.tar.gz#/%name-%version.tar

BuildRequires: libsidplayfp-devel >= 2.0
# Automatically added by buildreq on Thu Dec 03 2026
# optimized out: glibc-kernheaders-generic glibc-kernheaders-x86 gnu-config libgpg-error libstdc++-devel perl perl-Encode perl-Pod-Escapes perl-Pod-Simple perl-parent perl-podlators pkg-config python3-base sh5
BuildRequires: gcc-c++ libsidplayfp-devel perl-Pod-Usage python3

%description
A player for playing SID music modules originally created on the Commodore 64
and compatibles.

%prep
%setup

%build
%autoreconf
%configure
%make_build

%install
%makeinstall_std

%files
%doc AUTHORS* COPYING* NEWS* README* TODO*
%_bindir/sidplayfp
%_bindir/stilview
%_mandir/man?/sidplayfp.*
%_man1dir/stilview.1*

%changelog
* Mon Nov 23 2026 Ildar Mulyukov <ildar@altlinux.ru> 3.2.3-alt1
- new version

* Tue Aug 31 2021 Motsyo Gennadi <drool@altlinux.ru> 2.2.1-alt1
- 2.2.1

* Fri Feb 15 2019 Andrey Bychkov <mrdrew@altlinux.org> 1.4.3-alt2
- no return statement in the non-void function fixed (according g++8)

* Fri Oct 13 2017 Ildar Mulyukov <ildar@altlinux.ru> 1.4.3-alt1
- initial build for ALT Linux Sisyphus
