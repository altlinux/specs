%define _unpackaged_files_terminate_build 1
%define rust_volume_name seaweedfs-volume-rust
%global import_path github.com/seaweedfs/seaweedfs

Name: seaweedfs
Version: 4.60
Release: alt1

Summary: Enterprise-Grade Distributed Storage with Self-Healing
License: Apache-2.0
Group: System/Servers
URL: https://seaweedfs.com/
VCS: https://github.com/seaweedfs/seaweedfs.git

ExclusiveArch: %go_arches
ExcludeArch: %ix86

Source0: %name-%version.tar
Source1: %name-%version-vendor.tar
Source2: %name-%version-rust-vendor.tar
Source3: %name.sysconfig
Source4: %name.service
Source5: %rust_volume_name.service
Source6: %rust_volume_name.sysconfig

BuildRequires(pre): rpm-build-rust
BuildRequires(pre): rpm-build-golang
BuildRequires: rust
BuildRequires: rust-cargo
BuildRequires: libssl-devel
BuildRequires: protobuf-compiler

%description
SeaweedFS is a fast distributed storage system for blobs, objects, files,
and data lake, for billions of files! Blob store has O(1) disk seek,
cloud tiering. Filer supports Cloud Drive, xDC replication, Kubernetes,
POSIX FUSE mount, S3 API, S3 Gateway, Hadoop, WebDAV, encryption,
Erasure Coding. Enterprise version is at seaweedfs.com.

%package -n %rust_volume_name
Summary: Rust-based Volume Server for SeaweedFS
Group: System/Servers
Requires: %name = %version-%release

%description -n %rust_volume_name
Drop-in replacement for the Go volume server, written in Rust.
Binary compatible with Go server.
Same HTTP and gRPC protocols, seamless migration from Go volume server.

%prep
%setup -a1 -a2
%autopatch -p1

mkdir -p seaweed-volume/.cargo
cat > seaweed-volume/.cargo/config.toml <<EOF
[source.crates-io]
replace-with = "vendored-sources"
[source.vendored-sources]
directory = "vendor"
EOF

%build
export TOPSRCDIR="$PWD"
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"
%golang_prepare

cd $BUILDDIR/src/%import_path
export LDFLAGS="-X %import_path/weed/util.COMMIT=%version-%release"
%golang_build weed

# Rust volume server
cd $TOPSRCDIR/seaweed-volume
unset LDFLAGS
export RUSTFLAGS="${RUSTFLAGS} -g"
export CARGO_PROFILE_RELEASE_STRIP='none'
%rust_build

%install
export BUILDDIR="$PWD/.build"
export IGNORE_SOURCES=1
%golang_install

# Rust volume server
install -D -p -m 0755 $PWD/seaweed-volume/target/release/weed-volume \
%buildroot%_bindir/weed-volume

# install systemd services
install -D -p -m 0644 %SOURCE4 %buildroot%_unitdir/%name.service
install -D -p -m 0640 %SOURCE3 %buildroot%_sysconfdir/sysconfig/%name
install -D -p -m 0644 %SOURCE5 %buildroot%_unitdir/%rust_volume_name.service
install -D -p -m 0640 %SOURCE6 %buildroot%_sysconfdir/sysconfig/%rust_volume_name
install -d %buildroot%_localstatedir/%name
install -d %buildroot%_logdir/%name

%pre
%_sbindir/groupadd -r -f _%name ||:
%_sbindir/useradd -r -g _%name -d %_localstatedir/%name -s /dev/null -c "SeaweedFS daemon" _%name 2>/dev/null ||:

%post
%post_service %name

%preun
%preun_service %name

%post -n %rust_volume_name
%post_service %rust_volume_name

%preun -n %rust_volume_name
%preun_service %rust_volume_name

%files
%doc README.md LICENSE
%_bindir/weed
%_unitdir/%name.service
%config(noreplace) %attr(640,root,_%name) %_sysconfdir/sysconfig/%name
%dir %attr(750,_%name,_%name) %_localstatedir/%name
%dir %attr(750,_%name,_%name) %_logdir/%name

%files -n %rust_volume_name
%doc seaweed-volume/README.md
%_bindir/weed-volume
%_unitdir/%rust_volume_name.service
%config(noreplace) %attr(640,root,_%name) %_sysconfdir/sysconfig/%rust_volume_name

%changelog
* Fri Jan 01 2027 Evgeniy Martynenko <enimalojd@altlinux.org> 4.60-alt1
- New version (4.60).

* Mon Dec 21 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.59-alt1
- New version (4.59).

* Tue Dec 15 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.58-alt1
- New version (4.58).

* Wed Dec 09 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.57-alt1
- New version (4.57).

* Wed Dec 02 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.56-alt1
- New version (4.56).

* Mon Nov 23 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.55-alt1
- New version (4.55).

* Mon Nov 16 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.54-alt1
- New version (4.54).

* Mon Nov 09 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.53-alt1
- New version (4.53).

* Mon Oct 26 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.51-alt1
- New version (4.51).

* Fri Oct 23 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.49-alt1
- New version (4.49).

* Tue Sep 29 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.48-alt1
- New version (4.48).

* Tue Sep 15 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.47-alt1
- New version (4.47).

* Thu Sep 10 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.46-alt1
- New version (4.46).

* Tue Sep 01 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.45-alt1
- New version (4.45).

* Mon Aug 24 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.44-alt1
- New version (4.44).

* Mon Aug 17 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.42-alt1
- New version (4.42).

* Fri Aug 07 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.41-alt1
- New version (4.41).

* Mon Jul 20 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.40-alt1
- New version (4.40).

* Fri Jul 10 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.39-alt1
- New version (4.39).

* Mon Jul 06 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.38-alt1
- New version (4.38).

* Tue Jun 16 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.34-alt1
- New version (4.34).

* Wed Jun 03 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.31-alt1
- New version (4.31).

* Wed May 06 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.23-alt1
- New version (4.23).

* Tue Apr 14 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.20-alt1
- Updated from 4.19 to 4.20.
- Added sysconfig file to seaweedfs-volume-rust subpackage.
- Added systemd unit file to seaweedfs-volume-rust subpackage.

* Wed Apr 08 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.19-alt1
- Updated from 4.17 to 4.19.
- Added rust-based volume server as subpackage.

* Tue Mar 17 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.17-alt1
- Updated from 4.16 to 4.17.

* Tue Mar 10 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.16-alt1
- Updated from 4.15 to 4.16.

* Fri Mar 06 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 4.15-alt1
- Updated from 4.13 to 4.15.

* Sat Feb 21 2026 Martynenko Evgeniy <enimalojd@altlinux.org> 4.13-alt1
- Updated from 4.09 to 4.13.

* Wed Feb 04 2026 Martynenko Evgeniy <enimalojd@altlinux.org> 4.09-alt1
- Initial build for ALT.
