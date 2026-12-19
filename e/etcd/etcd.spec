%global import_path github.com/etcd-io/etcd

%define etcd_group etcd
%define etcd_user  etcd

%global _unpackaged_files_terminate_build 1

# git rev-parse --short v3.5.37^{commit}
%define git_commit 2f2d50f

Name: etcd
Version: 3.5.37
Release: alt1
Summary: A highly-available key value store for shared configuration
License: Apache-2.0
Group: System/Servers

Url: https://etcd.io
VCS: https://github.com/etcd-io/etcd

Source0: %name-%version.tar

Conflicts: etcd-for-kubernetes
Obsoletes: etcd3.5.15 < 3.5.16-alt3
Obsoletes: etcd3.5.16 < 3.5.16-alt3

ExclusiveArch: %go_arches
BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang golang >= 1.26

%description
Etcd is a distributed key value store that provides a reliable way to store data
across a cluster of machines. Etcd gracefully handles leader elections during network
partitions and will tolerate machine failure, including the leader.

%prep
%setup

for d in contrib etcdctl etcdutl pkg raft hack security; do
    mv $d/README.md README-$d.md
done
mv etcdctl/READMEv2.md READMEv2-etcdctl.md
mv client/v2/README.md README-clientv2.md
mv client/v3/README.md README-clientv3.md

%build
export CGO_ENABLED=0
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export LDFLAGS="-X go.etcd.io/etcd/api/v3/version.GitSHA=%git_commit"

%golang_prepare

cd .build/src/%import_path

%golang_build \
    server \
    etcdctl \
    etcdutl \
    tools/etcd-dump-db \
    tools/etcd-dump-logs \
    tools/etcd-dump-metrics \
#

%install
export BUILDDIR="$PWD/.build"
export IGNORE_SOURCES=1

%golang_install

mkdir -p -- \
    %buildroot%_sbindir \
    %buildroot%_unitdir \
    %buildroot%_sysconfdir/%name \
    %buildroot%_sysconfdir/sysconfig/%name.conf.d \
    %buildroot%_sharedstatedir/%name \
#

mv -f -- %buildroot%_bindir/server %buildroot%_sbindir/%name

sed \
    -e 's,@USER@,%etcd_user,g' \
    -e 's,@STATEDIR@,%_sharedstatedir/%name,g' \
    -e 's,@SYSCONFDIR@,%_sysconfdir/%name,g' \
    -e 's,@BINDIR@,%_sbindir,g' \
    < rpm/etcd.service > %buildroot%_unitdir/%name.service

install -D -p -m 0644 rpm/etcd.conf    %buildroot%_sysconfdir/%name/%name.conf

%pre
groupadd -r -f %etcd_group
useradd -r -g %etcd_group -d /dev/null -s /dev/null -n %etcd_user >/dev/null 2>&1 ||:

%post
%post_systemd %name.service

%preun
%preun_systemd %name.service

%files
%doc README.md etcd.conf.yml.sample
%doc README-*.md READMEv2-etcdctl.md
%dir %attr(770,%etcd_user,%etcd_group) %_sharedstatedir/%name
%dir %_sysconfdir/%name
%dir %_sysconfdir/sysconfig/%name.conf.d
%config(noreplace) %_sysconfdir/%name/%name.conf
%_bindir/etcdctl
%_bindir/etcdutl
%_bindir/etcd-dump-db
%_bindir/etcd-dump-logs
%_bindir/etcd-dump-metrics
%_sbindir/%name
%_unitdir/%name.service

%changelog
* Thu Dec 17 2026 Alexander Stepchenko <geochip@altlinux.org> 3.5.37-alt1
- 3.5.32 -> 3.5.37.
- Fixes:
  + CVE-2026-39821: Invoking failure to reject ASCII-only Punycode-encoded labels in golang.org/x/net/idna
    The 3.5.32-alt1 changelog listed this fix, but its Go 1.26.5 build
    left the conditional protection disabled. The protection was active
    in 3.5.32-alt2 with Go 1.27.1. This release includes the unconditional
    upstream fix.
  + CVE-2026-41178: OpenTelemetry-Go's baggage parsing no longer caps raw header length
  + CVE-2026-56852: Infinite loop on invalid input in golang.org/x/text
  + CVE-2026-73499: etcd: Watch API authorization bypass via open-ended range requests
  + CVE-2026-73500: etcd: `tlsListener.acceptLoop` spawns unbounded handshake goroutines with no deadline
  + CVE-2026-78659: HTTP/2 server memory exhaustion due to Trailer headers in net/http
  + CVE-2026-81870: OpenTelemetry-Go: Exporter config logging may leak endpoint URLs in info logs
  + CVE-2026-84304: gRPC-Go: Heap Memory Exhaustion (OOM) via HTTP/2 DATA Frame Fragmentation
  + CVE-2026-84445: gRPC-Go: Denial of Service (DoS) via crash due to missing `:authority` and `Host` headers in the xDS servers
  + CVE-2026-97044: Excessive CPU consumption in IDNA processing in net/http
  + CVE-2026-128085: opentelemetry-go: AttributeValueLengthLimit is fully bypassed by attribute values composed of valid U+FFFD runes
  + CVE-2026-128086: OpenTelemetry-Go: Eager W3C baggage-property materialization causes bounded memory-allocation amplification
  + GHSA-hrxh-6v49-42gf: gRPC-Go: xDS RBAC and HTTP/2 Vulnerabilities

* Mon Oct 05 2026 Alexey Shabalin <shaba@altlinux.org> 3.5.32-alt2
- Allow etcd environment overrides from sysconfig drop-ins.

* Fri Jul 10 2026 Alexander Stepchenko <geochip@altlinux.org> 3.5.32-alt1
- 3.5.28 -> 3.5.32.
- Fixes:
  + CVE-2026-29181: OpenTelemetry-Go multi-value `baggage` header extraction causes excessive allocations (remote dos amplification)
  + CVE-2026-39821: Invoking failure to reject ASCII-only Punycode-encoded labels in golang.org/x/net/idna
  + CVE-2026-39883: OpenTelemetry-Go has an incomplete fix for CVE-2026-24051: BSD kenv command not using absolute path enables PATH hijacking

* Wed Apr 01 2026 Alexander Stepchenko <geochip@altlinux.org> 3.5.28-alt1
- 3.5.26 -> 3.5.28.
- Fixes:
  + CVE-2026-24051: OpenTelemetry-Go Affected by Arbitrary Code Execution via PATH Hijacking
  + CVE-2026-27141: Sending certain HTTP/2 frames can cause a server to panic in golang.org/x/net
  + CVE-2026-33186: gRPC-Go has an authorization bypass via missing leading slash in :path
  + CVE-2026-33343: etcd: Nested etcd transactions bypass RBAC authorization checks
  + CVE-2026-33413: etcd: Authorization bypasses in multiple APIs

* Tue Jan 27 2026 Alexander Stepchenko <geochip@altlinux.org> 3.5.26-alt1
- 3.5.23 -> 3.5.26
- Fixes:
  + CVE-2025-47914: Malformed constraint may cause denial of service in golang.org/x/crypto/ssh/agent
  + CVE-2025-58181: Unbounded memory consumption in golang.org/x/crypto/ssh

* Tue Oct 14 2025 Alexander Stepchenko <geochip@altlinux.org> 3.5.23-alt1
- 3.5.16 -> 3.5.23
- Fixes:
  + CVE-2024-45337: Misuse of connection.serverAuthenticate may cause authorization bypass in golang.org/x/crypto
  + CVE-2024-45338: Non-linear parsing of case-insensitive content in golang.org/x/net/html
  + CVE-2024-51744: Bad documentation of error handling in ParseWithClaims can lead to potentially dangerous situations in golang-jwt
  + CVE-2025-22869: Potential denial of service in golang.org/x/crypto
  + CVE-2025-22870: HTTP Proxy bypass using IPv6 Zone IDs in golang.org/x/net
  + CVE-2025-22872: Incorrect Neutralization of Input During Web Page Generation in x/net in golang.org/x/net
  + CVE-2025-30204: jwt-go allows excessive memory allocation during header parsing

* Thu May 08 2025 Alexander Stepchenko <geochip@altlinux.org> 3.5.16-alt4
- Fix systemd service disabling before package deletion (Closes: #49768)

* Wed May 07 2025 Alexander Stepchenko <geochip@altlinux.org> 3.5.16-alt3
- Rename package back to etcd without version in the name

* Wed Mar 19 2025 Alexander Stepchenko <geochip@altlinux.org> 3.5.16-alt2
- Rename package to include version in the name

* Wed Oct 30 2024 Alexander Stepchenko <geochip@altlinux.org> 3.5.16-alt1
- 3.5.15 -> 3.5.16

* Wed Sep 18 2024 Alexander Stepchenko <geochip@altlinux.org> 3.5.15-alt1
- 3.5.12 -> 3.5.15 (Fixes: CVE-2023-45288, CVE-2024-24786)

* Mon Feb 05 2024 Alexey Shabalin <shaba@altlinux.org> 3.5.12-alt1
- 3.5.12

* Sat May 27 2023 Alexey Shabalin <shaba@altlinux.org> 3.5.9-alt1
- 3.5.9 (Fixes: CVE-2023-32082).

* Fri Apr 14 2023 Alexey Shabalin <shaba@altlinux.org> 3.5.8-alt1
- 3.5.8 (Fixes: CVE-2021-28235).

* Fri Jan 28 2022 Alexey Shabalin <shaba@altlinux.org> 3.5.1-alt1
- 3.5.1

* Thu Jan 27 2022 Alexey Shabalin <shaba@altlinux.org> 3.4.18-alt1
- 3.4.18

* Wed Jan 26 2022 Alexey Shabalin <shaba@altlinux.org> 3.4.15-alt2
- Update changelog.

* Thu Oct 28 2021 Paul Wolneykien <manowar@altlinux.org> 3.4.9-alt1.1
- Fix building on x86_64.

* Fri Mar 19 2021 Alexey Shabalin <shaba@altlinux.org> 3.4.15-alt1
- 3.4.15

* Fri Jan 15 2021 Alexey Shabalin <shaba@altlinux.org> 3.4.14-alt1
- 3.4.14

* Sat Sep 05 2020 Alexey Shabalin <shaba@altlinux.org> 3.4.13-alt1
- 3.4.13 (Fixes: CVE-2020-15106, CVE-2020-15112, CVE-2020-15113, CVE-2020-15114,
                 CVE-2020-15115, CVE-2020-15136).

* Fri May 29 2020 Alexey Shabalin <shaba@altlinux.org> 3.4.9-alt1
- 3.4.9.

* Tue Apr 28 2020 Alexey Shabalin <shaba@altlinux.org> 3.4.7-alt2
- add post_service and preun_service.

* Sun Apr 26 2020 Alexey Shabalin <shaba@altlinux.org> 3.4.7-alt1
- 3.4.7 (Fixes: CVE-2018-1098, CVE-2018-1099, CVE-2018-16886).

* Tue Aug 08 2017 Alexey Gladkov <legion@altlinux.ru> 3.2.5-alt1
- First build for ALTLinux.
