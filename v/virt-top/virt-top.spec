Name: virt-top
Version: 1.1.3
Release: alt1
Summary: Utility like top(1) for displaying virtualization stats

License: GPL-2.0-or-later
Group: Monitoring
Url: https://github.com/rwmjones/virt-top

# ocaml has no native compiler on i586; the package has no dependants there
ExcludeArch: %ix86

# Source-url: https://github.com/rwmjones/virt-top/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar

BuildRequires: autoconf automake gettext-tools
BuildRequires: ocaml ocaml-findlib
BuildRequires: ocaml-curses-devel >= 1.0.12
BuildRequires: ocaml-libvirt-devel >= 0.6.1.5
BuildRequires: ocaml-gettext-devel
BuildRequires: libxml2-devel libvirt-devel
BuildRequires: gettext perl-Pod-Perldoc

%description
virt-top is a top(1)-like utility for showing statistics of virtualized
domains. Many keys and command line options are the same as for top.
It uses libvirt to support a variety of virtualization systems.

%prep
%setup

%build
%autoreconf
%configure
%make_build
%make_build -C src virt-top.1

%install
%makeinstall_std
%find_lang %name
# Upstream does not install the generated manual page.
install -Dm644 src/virt-top.1 %buildroot%_man1dir/virt-top.1

%check
src/virt-top --version
src/virt-top --help

%files -f %name.lang
%doc COPYING README TODO
%_bindir/virt-top
%_man1dir/virt-top.1*

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 1.1.3-alt1
- initial build for Sisyphus (closes: #38401)

* Sun Dec 04 2016 Lenar Shakirov <snejok@altlinux.ru> 1.0.8-alt0.M80P.1
- Backport to P8

* Tue Nov 22 2016 Lenar Shakirov <snejok@altlinux.ru> 1.0.8-alt1
- Initial build for ALT (based on 1.0.8-20.fc26.src)
