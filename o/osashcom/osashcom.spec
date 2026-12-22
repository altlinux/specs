Summary: Reliable SSH over a serial port

%def_enable check

%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

Name: osashcom
Version: 0.5
Release: alt1

License: GPL-2.0-or-later
Group: Communications
URL: https://github.com/bonktree/osashcom

VCS: https://github.com/bonktree/osashcom
Source: %name-%version-%release.tar

BuildRequires(pre): rpm-macros-meson
BuildRequires: meson
BuildRequires: python3(docutils)
%if_enabled check
BuildRequires: /dev/pts
BuildRequires: re2c
%endif

%description
osashcom is an SSH server for a serial port.
It keeps the port open, starts "sshd -i" on two pipes
as soon as a client's identification string arrives,
and relays the session between the port and sshd,
so a machine whose only way out is a serial line can be reached with plain ssh(1).
It needs nothing but libc and ships with a systemd unit and a SysV init script.

SSH has no inherent reliance on TCP, IP or other communication services;
it only requires a single bidirectional reliable 8-bit safe data forwarding mechanism.
In many environments it is easy now to turn a serial port into a pipe for bytes,
so octets are sent and received unmodified.
If both ends are ready to talk SSH over the serial connection, they can!

The primary use case for this tool was originally the VirtualBox "tcpserver" serial port.
Nevertheless, authors believe it might be useful in other environments.

%prep
%setup -n %name-%version-%release
subst '/install_dir.*init[.]d/s,init.d,rc.d/init.d,' etc/meson.build
# The following is detected on i586:
# "uint8_t *q, *p;" leads to (q + 1 - p) having the type of int.
subst 's/q + 1 - p >/q + 1 > p +/' tests/test-banner.c

%conf
%meson

%build
%__meson_build

%install
%__meson_install

%check
%__meson_test

%files
%define _sysconfigdir %_sysconfdir/sysconfig
%_bindir/%name
%_man8dir/%name.8*
%_unitdir/%name@.service
%_initdir/%name
%ghost %config(missingok,noreplace) %_sysconfigdir/%name

%changelog
* Tue Dec 22 2026 Arseny Maslennikov <arseny@altlinux.org> 0.5-alt1
- 0.5.
