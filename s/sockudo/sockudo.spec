%define _unpackaged_files_terminate_build 1

%define _pseudouser_user     _sockudo
%define _pseudouser_group    _sockudo
%define _pseudouser_home     %_localstatedir/sockudo

Name: sockudo
Version: 5.3.0
Release: alt1

Summary: A self-hosted realtime platform
License: MIT
Group: System/Servers
Url: https://sockudo.io
Vcs: https://github.com/sockudo/sockudo.git

ExcludeArch: i586

BuildRequires(pre): rpm-macros-rust
BuildRequires(pre): rpm-build-systemd
BuildRequires: rpm-build-rust
BuildRequires: rpm-build-systemd
BuildRequires: libssl-devel
BuildRequires: libprotobuf-devel
BuildRequires: redis
BuildRequires: /proc

Source: %name-%version.tar
Source1: vendor.tar
Source2: sockudo.service
Source3: 50-sockudo.preset
Source4: sockudo-test-redis.sh
Patch: %name-%version-cross-compiler.patch

%description
Sockudo is a high-performance Rust realtime server for WebSocket and
HTTP publish workloads. It keeps strict Protocol V1 compatibility with
the Pusher protocol, then adds Protocol V2 features for teams that need
stronger delivery semantics and product-level control.

%prep
%setup -a1
%autopatch -p1
%rust_prep

%build
%rust_build

%install
%rust_install sockudo
install -Dm644 %{SOURCE2} %buildroot%_unitdir/sockudo.service
install -Dm644 %{SOURCE3} %buildroot%_presetdir/50-sockudo.preset
install -dm0750 %buildroot%_sysconfdir/sockudo
install -Dpm0640 config/config.toml %buildroot%_sysconfdir/sockudo/config.toml
install -dm0750 %buildroot%_pseudouser_home

%check
export PROTOC_INCLUDE=%_includedir
bash "%{SOURCE4}" <<'EOF'
%rust_test -- --test-threads=1
EOF

%pre
%_sbindir/groupadd -r -f %_pseudouser_group 2>/dev/null ||:
%_sbindir/useradd -r -g %_pseudouser_group -c 'The Sockudo realtime server' \
    -d %_pseudouser_home -M -s /sbin/nologin %_pseudouser_user >/dev/null 2>&1 ||:

%post
%systemd_post sockudo.service

%preun
%systemd_preun sockudo.service

%postun
%systemd_postun_with_restart sockudo.service

%files
%doc LICENSE README.md
%_bindir/sockudo
%_unitdir/sockudo.service
%_presetdir/50-sockudo.preset
%dir %attr(0750,root,%_pseudouser_group) %_sysconfdir/sockudo
%config(noreplace) %attr(0640,root,%_pseudouser_group) %_sysconfdir/sockudo/config.toml
%dir %attr(0750,%_pseudouser_user,%_pseudouser_group) %_pseudouser_home

%changelog
* Tue Dec 22 2026 Mikhail Nogin <joycap@altlinux.org> 5.3.0-alt1
- Update to v5.3.0.

* Tue Nov 24 2026 Mikhail Nogin <joycap@altlinux.org> 5.2.0-alt3
- Moved Redis test setup to a separate script.
- Set Rust flags via the rustflags macro.

* Tue Nov 24 2026 Mikhail Nogin <joycap@altlinux.org> 5.2.0-alt2
- Fix FTBFS due to a test race.

* Tue Nov 10 2026 Mikhail Nogin <joycap@altlinux.org> 5.2.0-alt1
- Update to v5.2.0.

* Tue Oct 06 2026 Mikhail Nogin <joycap@altlinux.org> 5.1.0-alt1
- Update to v5.1.0.

* Tue Jul 28 2026 Mikhail Nogin <joycap@altlinux.org> 4.7.0-alt1
- Initial build for Sisyphus.
