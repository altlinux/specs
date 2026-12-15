%global _unpackaged_files_terminate_build 1
%def_disable check
# Disabled by upstream.
# EBPF support.
%def_without ebpf
# Apache Avro encoding support.
%def_without avro
# Apache Arrow support.
%def_without arrow
# Jemalloc support (memory allocator).
%def_with jemalloc

Name: fluent-bit
Version: 5.2.2
Release: alt1

Summary: Fast data collector for Linux

License: Apache-2.0
Group: Monitoring
Url: https://github.com/fluent/fluent-bit
Vcs: https://github.com/fluent/fluent-bit

Packager: Leontiy Volodin <lvol@altlinux.org>

Source: %name-%version.tar
Patch0: %name-%version-%release.patch
# Fix up some install paths in CMake. Not upstream
Patch1: 0002-CMake-fix-up-install-paths.patch
# Add -fPIC to jemalloc build. Not upstream
Patch2: 0003-jemalloc-add-fPIC-to-CFLAGS.patch

ExcludeArch: armh ppc64le

BuildRequires(pre): rpm-macros-cmake
# Automatically added by buildreq on Mon Nov 18 2024
# optimized out: cmake-modules glibc-kernheaders-generic glibc-kernheaders-x86 libgpg-error libp11-kit libsasl2-3 libssl-devel pkg-config python3-base sh5
BuildRequires: gcc-c++ cmake flex libbacktrace-devel libcares-devel libedit-devel libluajit-devel libnghttp2-devel libpq-devel librdkafka-devel libsystemd-devel libyaml-devel libsqlite3-devel libmsgpack-c-devel libzstd-devel
BuildRequires: libssl-devel libsasl2-devel libcurl-devel
# BuildRequires: libidn2-devel libbrotli-devel libkrb5-devel libpsl-devel libgsasl-devel libssh2-devel
# libudev-devel BR is needed for systemd input plugin
BuildRequires: libudev-devel
%if_with jemalloc
BuildRequires: libjemalloc-devel
%endif
%if_with arrow
BuildRequires: libarrow-glib-devel
%endif
%if_with ebpf
BuildRequires: clang-devel libbpf-devel liblzma-devel
%endif
%if_enabled check
BuildRequires: ctest
%endif
# temporarily in-source (by upstream)
# BuildRequires: libsqlite3-devel

%description
Fluent Bit is a fast Log Processor and Forwarder.
Its part of the Fluentd Ecosystem and a CNCF sub-project.
Fluent Bit allows to collect log events or metrics from different sources,
process them and deliver them to different backends such as
Fluentd, Elasticsearch, NATS, InfluxDB or any custom HTTP end-point within
others.
In addition, Fluent Bit comes with full Stream Processing capabilities:
data manipulation and analytics using SQL queries.

%prep
%setup
%patch0 -p1
%patch1 -p1
%patch2 -p1
sed -i 's|c-ares|cares|' \
    cmake/cares.cmake

%build
%add_optflags -I%_includedir/librdkafka/
%cmake \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DPACKAGE_VERSION=%version \
    -DENABLE_LIB_ONLY=Off \
    -DFLB_EXAMPLES=Off \
    -DFLB_OUT_SLACK=Off \
    -DFLB_IN_SYSTEMD=On \
    -DFLB_OUT_TD=Off \
    -DFLB_OUT_ES=On \
    -DFLB_OUT_PGSQL=On \
    -DFLB_OUT_KAFKA=On \
    -DFLB_IN_KAFKA=On \
    -DFLB_IN_BLOB=On \
    -DFLB_SHARED_LIB=Off \
    -DFLB_PREFER_SYSTEM_LIBS=On \
    -DFLB_TESTS_RUNTIME=On \
    -DFLB_TESTS_INTERNAL=Off \
    -DFLB_RELEASE=On \
    -DFLB_DEBUG=Off \
    -DFLB_TLS=On \
    -DFLB_LUAJIT=On \
    -DFLB_FILTER_LUA=On \
    -DFLB_HTTP_SERVER=On \
    -DFLB_CONFIG_YAML=On \
    -DFLB_SASL_ENABLED=On \
    -DFLB_SASL_OAUTHBEARER_ENABLED=On \
    -DFLB_KAFKA_MSK_IAM_ENABLED=On \
    -DFLB_HAVE_AWS_MSK_IAM=On \
    -DWITH_SASL_OAUTHBEARER=On \
    -DWITH_OAUTHBEARER_OIDC=On \
%if_with jemalloc
    -DFLB_JEMALLOC=On \
%endif
%if_with arrow
    -DFLB_ARROW=On \
%endif
%if_with avro
    -DFLB_AVRO_ENCODER=On \
%endif
%if_with ebpf
    -DFLB_IN_EBPF=On \
%endif
%ifarch loongarch64
    -DFLB_WASM=Off \
%endif
#

%cmake_build

%install
%cmake_install
# We don't ship headers and shared library for plugins (yet)
rm -rvf %buildroot%_includedir

%check
cd %_cmake__builddir
ctest

%post
%post_service %name.service

%preun
%preun_service %name.service

%files
%doc LICENSE README.md MAINTAINERS.md CODE_OF_CONDUCT.md CONTRIBUTING.md GOLANG_OUTPUT_PLUGIN.md GOVERNANCE.md
%doc conf
%dir %_sysconfdir/%name
%config(noreplace) %_sysconfdir/%name/*.conf
%_bindir/%name
%_unitdir/%name.service

%changelog
* Tue Dec 15 2026 Leontiy Volodin <lvol@altlinux.org> 5.2.2-alt1
- New version 5.2.2.

* Fri Nov 27 2026 Leontiy Volodin <lvol@altlinux.org> 5.2.1-alt2
- Enabled SASL/OAUTHBEARER support with any librdkafka.

* Wed Nov 25 2026 Leontiy Volodin <lvol@altlinux.org> 5.2.1-alt1
- New version 5.2.1.

* Tue Nov 10 2026 Leontiy Volodin <lvol@altlinux.org> 5.2.0-alt1
- New version 5.2.0.

* Thu Oct 22 2026 Leontiy Volodin <lvol@altlinux.org> 5.1.5-alt1
- New version 5.1.5.

* Wed Oct 14 2026 Leontiy Volodin <lvol@altlinux.org> 5.1.4-alt1
- New version 5.1.4.

* Thu Oct 01 2026 Leontiy Volodin <lvol@altlinux.org> 5.1.3-alt1
- New version 5.1.3.

* Wed Sep 09 2026 Leontiy Volodin <lvol@altlinux.org> 5.1.2-alt1
- New version 5.1.2.

* Mon Aug 17 2026 Leontiy Volodin <lvol@altlinux.org> 5.1.1-alt1
- New version 5.1.1.

* Thu Aug 06 2026 Leontiy Volodin <lvol@altlinux.org> 5.1.0-alt1
- New version 5.1.0.

* Mon Jul 06 2026 Leontiy Volodin <lvol@altlinux.org> 5.0.9-alt1
- New version 5.0.9.

* Thu Jun 25 2026 Leontiy Volodin <lvol@altlinux.org> 5.0.8-alt1
- New version 5.0.8.

* Mon Jun 08 2026 Leontiy Volodin <lvol@altlinux.org> 5.0.7-alt1
- New version 5.0.7.

* Mon Jun 01 2026 Leontiy Volodin <lvol@altlinux.org> 5.0.6-alt1
- New version 5.0.6.

* Fri May 08 2026 Leontiy Volodin <lvol@altlinux.org> 5.0.5-alt1
- New version 5.0.5.

* Mon May 04 2026 Leontiy Volodin <lvol@altlinux.org> 5.0.4-alt1
- New version 5.0.4.

* Wed Apr 15 2026 Leontiy Volodin <lvol@altlinux.org> 5.0.3-alt1
- New version 5.0.3.

* Thu Apr 02 2026 Leontiy Volodin <lvol@altlinux.org> 5.0.2-alt1
- New version 5.0.2.

* Tue Mar 31 2026 Leontiy Volodin <lvol@altlinux.org> 5.0.1-alt1
- New version 5.0.1.

* Wed Mar 25 2026 Leontiy Volodin <lvol@altlinux.org> 5.0.0-alt1
- New version 5.0.0.

* Fri Feb 20 2026 Leontiy Volodin <lvol@altlinux.org> 4.2.3-alt1
- New version 4.2.3.

* Wed Dec 24 2025 Leontiy Volodin <lvol@altlinux.org> 4.2.2-alt1
- New version 4.2.2.

* Mon Dec 15 2025 Leontiy Volodin <lvol@altlinux.org> 4.2.1-alt1
- New version 4.2.1.

* Wed Nov 12 2025 Leontiy Volodin <lvol@altlinux.org> 4.2.0-alt1
- New version 4.2.0.

* Mon Oct 13 2025 Leontiy Volodin <lvol@altlinux.org> 4.1.1-alt1
- New version 4.1.1.

* Thu Sep 25 2025 Leontiy Volodin <lvol@altlinux.org> 4.1.0-alt1
- New version 4.1.0.

* Fri Sep 19 2025 Leontiy Volodin <lvol@altlinux.org> 4.0.10-alt1
- New version 4.0.10.

* Mon Sep 08 2025 Leontiy Volodin <lvol@altlinux.org> 4.0.9-alt1
- New version 4.0.9.

* Thu Aug 21 2025 Leontiy Volodin <lvol@altlinux.org> 4.0.8-alt1
- New version 4.0.8.

* Mon Aug 11 2025 Leontiy Volodin <lvol@altlinux.org> 4.0.7-alt1
- New version 4.0.7.

* Wed Jul 23 2025 Leontiy Volodin <lvol@altlinux.org> 4.0.5-alt1
- New version 4.0.5.
- Built with system libzstd and msgpack-c.

* Mon Jul 14 2025 Leontiy Volodin <lvol@altlinux.org> 4.0.4-alt1
- New version 4.0.4.

* Mon Jun 02 2025 Leontiy Volodin <lvol@altlinux.org> 4.0.3-alt1
- New version 4.0.3.

* Wed May 28 2025 Leontiy Volodin <lvol@altlinux.org> 4.0.2-alt1
- New version 4.0.2.

* Thu Apr 24 2025 Leontiy Volodin <lvol@altlinux.org> 4.0.1-alt1
- New version 4.0.1.

* Wed Apr 02 2025 Leontiy Volodin <lvol@altlinux.org> 4.0.0-alt1
- New version 4.0.0.

* Thu Mar 27 2025 Leontiy Volodin <lvol@altlinux.org> 3.2.10-alt1
- New version 3.2.10.

* Wed Mar 19 2025 Leontiy Volodin <lvol@altlinux.org> 3.2.9-alt1
- New version 3.2.9.

* Wed Mar 05 2025 Leontiy Volodin <lvol@altlinux.org> 3.2.8-alt1
- New version 3.2.8.

* Thu Feb 27 2025 Ivan A. Melnikov <iv@altlinux.org> 3.2.7-alt1.3
- NMU: build w/o WASM on loongarch64 (fixes FTBFS).

* Thu Feb 27 2025 Leontiy Volodin <lvol@altlinux.org> 3.2.7-alt1.2
- Simplified backport to older branches.

* Thu Feb 27 2025 Leontiy Volodin <lvol@altlinux.org> 3.2.7-alt1.1
- Added BuildRequires.

* Wed Feb 26 2025 Leontiy Volodin <lvol@altlinux.org> 3.2.7-alt1
- New version 3.2.7.
- Fixes:
  + CVE-2024-50608: in_prometheus_remote_write: fix handling of content-length.
  + CVE-2024-50609: in_opentelemetry: fix handling of content-length.

* Wed Feb 12 2025 Leontiy Volodin <lvol@altlinux.org> 3.2.6-alt1
- New version 3.2.6.

* Tue Jan 28 2025 Leontiy Volodin <lvol@altlinux.org> 3.2.5-alt1
- New version 3.2.5.

* Thu Jan 09 2025 Leontiy Volodin <lvol@altlinux.org> 3.2.4-alt1
- New version 3.2.4.

* Fri Dec 20 2024 Leontiy Volodin <lvol@altlinux.org> 3.2.3-alt1
- New version 3.2.3.

* Fri Nov 29 2024 Leontiy Volodin <lvol@altlinux.org> 3.2.2-alt1
- New version 3.2.2.

* Mon Nov 18 2024 Leontiy Volodin <lvol@altlinux.org> 3.2.1-alt1
- New version 3.2.1.
- Prefered system libraries instead built-in.
- Cleanup BRs.
- Enabled support:
  + luajit and filter_lua;
  + jemalloc (memory allocator).

* Wed Nov 06 2024 Leontiy Volodin <lvol@altlinux.org> 3.1.10-alt1
- New version 3.1.10.
- Added vcs tag.

* Mon Sep 30 2024 Leontiy Volodin <lvol@altlinux.org> 3.1.9-alt1
- New version.

* Tue Sep 17 2024 Leontiy Volodin <lvol@altlinux.org> 3.1.8-alt1
- New version.

* Wed Sep 04 2024 Leontiy Volodin <lvol@altlinux.org> 3.1.7-alt1
- New version.

* Thu Aug 15 2024 Leontiy Volodin <lvol@altlinux.org> 3.1.6-alt1
- New version.

* Tue Aug 13 2024 Leontiy Volodin <lvol@altlinux.org> 3.1.5-alt1
- New version.

* Mon Jul 29 2024 Leontiy Volodin <lvol@altlinux.org> 3.1.4-alt1
- New version.

* Mon Jul 22 2024 Leontiy Volodin <lvol@altlinux.org> 3.1.3-alt1
- New version.

* Thu Jul 11 2024 Leontiy Volodin <lvol@altlinux.org> 3.1.1-alt1
- New version.

* Wed Jul 03 2024 Leontiy Volodin <lvol@altlinux.org> 3.0.7-alt1
- New version.

* Tue May 28 2024 Leontiy Volodin <lvol@altlinux.org> 3.0.6-alt1
- New version.

* Tue May 21 2024 Leontiy Volodin <lvol@altlinux.org> 3.0.4-alt1
- New version.

* Thu May 02 2024 Leontiy Volodin <lvol@altlinux.org> 3.0.3-alt1
- New version.

* Mon Apr 15 2024 Leontiy Volodin <lvol@altlinux.org> 3.0.2-alt1
- New version.

* Mon Apr 08 2024 Leontiy Volodin <lvol@altlinux.org> 3.0.1-alt1
- New version.

* Fri Mar 22 2024 Leontiy Volodin <lvol@altlinux.org> 3.0.0-alt1
- New version.
- Cleanup BuildRequires.
- Updated license tag.

* Fri Jan 19 2024 Leontiy Volodin <lvol@altlinux.org> 2.2.2-alt1
- New version.

* Mon Dec 25 2023 Leontiy Volodin <lvol@altlinux.org> 2.2.1-alt1
- New version.

* Tue Nov 14 2023 Leontiy Volodin <lvol@altlinux.org> 2.2.0-alt1
- New version.

* Tue Sep 26 2023 Leontiy Volodin <lvol@altlinux.org> 2.1.10-alt1
- New version.

* Thu Sep 07 2023 Leontiy Volodin <lvol@altlinux.org> 2.1.9-alt1
- New version.

* Wed Jul 26 2023 Leontiy Volodin <lvol@altlinux.org> 2.1.8-alt1
- New version.
- NMU:
  + Cleanup spec.
  + Removed obsoleted patch.

* Fri Jul 14 2023 Leontiy Volodin <lvol@altlinux.org> 2.1.7-alt1
- New version.

* Mon Jun 26 2023 Leontiy Volodin <lvol@altlinux.org> 2.1.6-alt1
- New version.

* Fri Jun 16 2023 Leontiy Volodin <lvol@altlinux.org> 2.1.5-alt1
- New version.

* Mon May 29 2023 Leontiy Volodin <lvol@altlinux.org> 2.1.4-alt1
- New version.

* Wed Apr 26 2023 Leontiy Volodin <lvol@altlinux.org> 2.1.2-alt1
- New version.

* Fri Apr 21 2023 Leontiy Volodin <lvol@altlinux.org> 2.1.1-alt1
- New version.

* Wed Apr 05 2023 Leontiy Volodin <lvol@altlinux.org> 2.0.11-alt1
- New version.

* Thu Mar 16 2023 Leontiy Volodin <lvol@altlinux.org> 2.0.10-alt1
- New version.

* Tue Feb 07 2023 Leontiy Volodin <lvol@altlinux.org> 2.0.9-alt1
- New version.

* Mon Dec 26 2022 Leontiy Volodin <lvol@altlinux.org> 2.0.8-alt1
- New version.
- Enabled in_kafka module.

* Wed Dec 21 2022 Leontiy Volodin <lvol@altlinux.org> 2.0.7-alt1
- New version.

* Mon Nov 28 2022 Leontiy Volodin <lvol@altlinux.org> 2.0.6-alt1
- New version.

* Mon Nov 21 2022 Leontiy Volodin <lvol@altlinux.org> 2.0.5-alt1
- New version.
- Updated the patches.
- Disabled in_kafka module.
- Excluded armh and ppc64le.

* Mon Oct 03 2022 Leontiy Volodin <lvol@altlinux.org> 1.9.9-alt1
- New version.
- Built with external c-ares instead built-in (ALT #43888).

* Mon Sep 26 2022 Alexey Shabalin <shaba@altlinux.org> 1.9.8-alt1
- new version 1.9.8

* Fri Jul 01 2022 Alexey Shabalin <shaba@altlinux.org> 1.9.5-alt2
- Build with ElasticSearch support.
- Disable build shared lib.
- Cleanup BR:.

* Fri Jun 24 2022 Leontiy Volodin <lvol@altlinux.org> 1.9.5-alt1
- New version.
- Enabled yaml support by default.

* Thu Jun 09 2022 Leontiy Volodin <lvol@altlinux.org> 1.9.4-alt1
- New version.
- Disabled luajit and filter_lua support (ALT #42618).

* Thu Mar 03 2022 Nikolay Burykin <bne@altlinux.org> 1.8.12-alt2
- Add build option -DFLB_OUT_KAFKA=On

* Tue Feb 15 2022 Leontiy Volodin <lvol@altlinux.org> 1.8.12-alt1
- Initial build for ALT Sisyphus (thanks fedora for the spec).
