%define _unpackaged_files_terminate_build 1

Name: opentelemetry-semconv
Version: 1.45.0
Release: alt1

Summary: OpenTelemetry semantic conventions for Java
License: Apache-2.0
Group: Development/Java
URL: https://github.com/open-telemetry/semantic-conventions-java
VCS: https://github.com/open-telemetry/semantic-conventions-java.git
Packager: Ivan Khanas <xeno@altlinux.org>

Source: %name-%version.tar
Patch: %name-system.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: biz-aQute-bnd-gradle-plugins
BuildRequires: opentelemetry-java-api
BuildRequires: junit5
BuildRequires: apiguardian
BuildRequires: assertj-core

%description
Java classes generated from the stable OpenTelemetry semantic conventions.

%package incubating
Summary: Incubating OpenTelemetry semantic conventions for Java
Group: Development/Java

%description incubating
Java classes generated from the incubating OpenTelemetry semantic conventions.

%prep
%setup
%autopatch -p1
%mvn_package :opentelemetry-semconv-incubating incubating

%build
# Sisyphus Bnd 7.1 accesses Task.project while creating the bundle.
%gradle_publish --no-daemon --no-configuration-cache

%install
%gradle_register \
    --artifacts=opentelemetry-semconv-%version,opentelemetry-semconv-incubating-%version-alpha
%gradle_install

%check
# The OSGi integration suite needs org.osgi.test.junit5 and Aries SPI Fly.
%gradle_check --no-daemon --no-configuration-cache

%files -f .mfiles
%doc LICENSE

%files incubating -f .mfiles-incubating

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 1.45.0-alt1
- Initial build for Sisyphus.
