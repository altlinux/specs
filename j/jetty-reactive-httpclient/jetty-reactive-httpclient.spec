%define _unpackaged_files_terminate_build 1

Name: jetty-reactive-httpclient
Version: 4.1.5
Release: alt1

Summary: Reactive Streams adapter for the Jetty HTTP client
License: Apache-2.0
Group: Development/Java
URL: https://github.com/jetty-project/jetty-reactive-httpclient
VCS: https://github.com/jetty-project/jetty-reactive-httpclient.git
BuildArch: noarch

Source: %name-%version.tar
Patch0: 0001-Build-the-Jetty-Reactive-HTTP-client-offline.patch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(io.reactivex.rxjava3:rxjava)
BuildRequires: mvn(org.apache.felix:maven-bundle-plugin)
BuildRequires: mvn(org.apache.maven.plugins:maven-enforcer-plugin)
BuildRequires: mvn(org.awaitility:awaitility)
BuildRequires: mvn(org.eclipse.jetty:jetty-client)
BuildRequires: mvn(org.eclipse.jetty:jetty-server)
BuildRequires: mvn(org.eclipse.jetty.http2:jetty-http2-client-transport)
BuildRequires: mvn(org.eclipse.jetty.http2:jetty-http2-server)
BuildRequires: mvn(org.junit.jupiter:junit-jupiter)
BuildRequires: mvn(org.reactivestreams:reactive-streams)
BuildRequires: mvn(org.slf4j:slf4j-api:2)

%description
Reactive Streams request and response handling for the Jetty HTTP client.

%prep
%setup
%autopatch -p1

%build
%mvn_build -j

%install
%mvn_install

%files -f .mfiles
%doc LICENSE

%changelog

* Tue Nov 24 2026 Ivan Khanas <xeno@altlinux.org> 4.1.5-alt1

- Initial build for ALT.
