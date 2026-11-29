%define _unpackaged_files_terminate_build 1

Name: reactor-netty
Version: 1.3.8
Release: alt1

Summary: Reactive network and HTTP APIs for Netty
License: Apache-2.0
Group: Development/Java
URL: https://github.com/reactor/reactor-netty
VCS: https://github.com/reactor/reactor-netty.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Use-the-current-Netty-io_uring-transport-on-Java-11-.patch
Patch1: 0002-Build-Reactor-Netty-against-the-system-Netty-and-Rea.patch
Patch2: 0003-Resolve-the-loopback-hostname-in-address-tests.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: biz-aQute-bnd-gradle-plugins
BuildRequires: java-21-openjdk-devel
BuildRequires: xgradle
BuildRequires: mvn(io.micrometer:context-propagation)
BuildRequires: mvn(io.micrometer:micrometer-core)
BuildRequires: mvn(io.micrometer:micrometer-tracing)
BuildRequires: mvn(io.netty:netty-codec-haproxy)
BuildRequires: mvn(io.netty:netty-codec-http)
BuildRequires: mvn(io.netty:netty-codec-http2)
BuildRequires: mvn(io.netty:netty-codec-http3)
BuildRequires: mvn(io.netty:netty-handler)
BuildRequires: mvn(io.netty:netty-handler-proxy)
BuildRequires: mvn(io.netty:netty-resolver-dns)
BuildRequires: mvn(io.netty:netty-transport-classes-epoll)
BuildRequires: mvn(io.netty:netty-transport-classes-io_uring)
BuildRequires: mvn(io.netty:netty-transport-classes-kqueue)
BuildRequires: mvn(io.projectreactor:reactor-core)
BuildRequires: mvn(io.projectreactor.addons:reactor-pool)
BuildRequires: mvn(org.assertj:assertj-core)
BuildRequires: mvn(org.jspecify:jspecify)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter-engine)
BuildRequires: mvn(org.junit.platform:junit-platform-launcher)
BuildRequires: mvn(org.slf4j:slf4j-api)

%description
Reactor Netty provides Reactive Streams networking and HTTP APIs
on top of Netty. This package groups the core and HTTP modules.

%package core
Summary: Reactive network transport for Netty
Group: Development/Java

%description core
Network resources, connections and reactive TCP and UDP support.

%package http
Summary: Reactive HTTP client and server for Netty
Group: Development/Java

%description http
Reactive HTTP and WebSocket clients and servers using Netty.

%prep
%setup
%autopatch -p1

%build
%gradle_publish

%install
%mvn_package :reactor-netty-core core
%mvn_package :reactor-netty-http http
%gradle_register --artifacts=reactor-netty-
%gradle_install

%check
%gradle_check

%files -f .mfiles
%doc LICENSE

%files core -f .mfiles-core

%files http -f .mfiles-http

%changelog

* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 1.3.8-alt1

- Initial build for ALT.
