%define _unpackaged_files_terminate_build 1

Name: eclipse-equinox-registry
Version: 4.41
Release: alt1

Summary: Eclipse extension registry and runtime services
License: EPL-2.0
Group: Development/Java
URL: https://eclipse.dev/equinox/
VCS: https://github.com/eclipse-equinox/equinox.git
BuildArch: noarch

Source0: %name-%version.tar
Source1: registry.pom
Source2: preferences.pom
Source3: app.pom
Source4: bidi.pom
Source5: registry-reactor.pom

BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: maven-local
BuildRequires: mvn(org.eclipse.platform:org.eclipse.core.jobs)
BuildRequires: mvn(org.eclipse.platform:org.eclipse.equinox.common)
BuildRequires: mvn(org.eclipse.platform:org.eclipse.osgi)
BuildRequires: mvn(org.osgi:org.osgi.service.prefs)
BuildRequires: mvn(org.osgi:org.osgi.service.event)
BuildRequires: mvn(org.osgi:osgi.annotation)
BuildRequires: mvn(org.apache.maven.surefire:surefire-junit4)
BuildRequires: mvn(junit:junit)

%description
The Equinox extension registry manages Eclipse application extensions
and their configuration.

%package -n eclipse-equinox-preferences
Summary: Eclipse preferences service
Group: Development/Java

%description -n eclipse-equinox-preferences
Hierarchical preferences and the OSGi Preferences Service implementation.

%package -n eclipse-equinox-app
Summary: Eclipse application container
Group: Development/Java

%description -n eclipse-equinox-app
The application container and OSGi application services for Equinox.

%package -n eclipse-equinox-bidi
Summary: Equinox support for bidirectional text
Group: Development/Java

%description -n eclipse-equinox-bidi
Structured bidirectional text processing and extension integration.

%prep
%setup
mkdir -p .alt-reactor/.mvn .alt-{registry,preferences,app,bidi}
cp %SOURCE1 .alt-registry/pom.xml
cp %SOURCE2 .alt-preferences/pom.xml
cp %SOURCE3 .alt-app/pom.xml
cp %SOURCE4 .alt-bidi/pom.xml
cp %SOURCE5 .alt-reactor/pom.xml
mkdir -p .alt-app/src/main/java
cp -a bundles/org.eclipse.equinox.app/src/. .alt-app/src/main/java/
cp -a bundles/org.eclipse.equinox.app/osgi/. .alt-app/src/main/java/
sed -i 's/\.qualifier$//' \
    bundles/org.eclipse.equinox.{registry,preferences,app,bidi}/META-INF/MANIFEST.MF

%build
cd .alt-reactor
%mvn_package :equinox-registry-reactor __noinstall
%mvn_build -s -j

%install
cd .alt-reactor
%mvn_install

%files -f .alt-reactor/.mfiles-org.eclipse.equinox.registry
%doc LICENSE NOTICE

%files -n eclipse-equinox-preferences -f .alt-reactor/.mfiles-org.eclipse.equinox.preferences

%files -n eclipse-equinox-app -f .alt-reactor/.mfiles-org.eclipse.equinox.app

%files -n eclipse-equinox-bidi -f .alt-reactor/.mfiles-org.eclipse.equinox.bidi

%changelog
* Wed Nov 25 2026 Ivan Khanas <xeno@altlinux.org> 4.41-alt1
- Initial build for ALT.
