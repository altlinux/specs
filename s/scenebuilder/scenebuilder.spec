%define _unpackaged_files_terminate_build 1

Name: scenebuilder
Version: 11.0.6
Release: alt1

Summary: Visual UI designer for JavaFX applications
License: BSD-3-Clause
Group: Development/Java
URL: https://github.com/gluonhq/scenebuilder
VCS: https://github.com/JetBrains/scenebuilder.git

Source: %name-%version.tar
Patch0: scenebuilder-system-openjfx.patch
Patch1: scenebuilder-openjfx-api.patch

ExcludeArch: %ix86

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-25-openjdk-devel
BuildRequires: fonts-ttf-dejavu
BuildRequires: mvn(org.openjdk.nashorn:nashorn-core)

BuildRequires: mvn(org.openjfx:javafx-base)
BuildRequires: mvn(org.openjfx:javafx-controls)
BuildRequires: mvn(org.openjfx:javafx-fxml)
BuildRequires: mvn(org.openjfx:javafx-graphics)
BuildRequires: mvn(org.openjfx:javafx-media)
BuildRequires: mvn(org.openjfx:javafx-swing)
BuildRequires: mvn(org.openjfx:javafx-web)

# Runtime APIs used by the kit and the application.
BuildRequires: mvn(org.eclipse.aether:aether-api)
BuildRequires: mvn(org.eclipse.aether:aether-impl)
BuildRequires: mvn(org.eclipse.aether:aether-connector-basic)
BuildRequires: mvn(org.eclipse.aether:aether-transport-file)
BuildRequires: mvn(org.eclipse.aether:aether-transport-http)
BuildRequires: mvn(org.apache.maven:maven-aether-provider)
BuildRequires: mvn(org.apache.commons:commons-lang3)
BuildRequires: mvn(org.apache.httpcomponents:httpclient)
BuildRequires: mvn(javax.json:javax.json-api)
BuildRequires: mvn(org.glassfish:javax.json)

# Upstream unit-test and test-compile dependencies.
BuildRequires: mvn(junit:junit)
BuildRequires: mvn(org.assertj:assertj-core)

%description
Scene Builder is a visual layout tool for JavaFX applications. It includes a
standalone application module and a reusable kit of JavaFX controls.

%package kit
Summary: Reusable JavaFX controls from Scene Builder
Group: Development/Java

%description kit
The Scene Builder Kit contains reusable JavaFX controls. It is published under
the upstream com.gluonhq.scenebuilder coordinates and the JetBrains dependency
coordinate org.jetbrains.intellij.deps:scenebuilderkit.

%prep
%setup -q
%autopatch -p1
%mvn_package com.gluonhq.scenebuilder:scenebuilder %name
%mvn_package com.gluonhq.scenebuilder:scenebuilder-kit %{name}-kit
%mvn_alias com.gluonhq.scenebuilder:scenebuilder-kit \
    org.jetbrains.intellij.deps:scenebuilderkit

%build
%gradle_publish

%install
%gradle_register --artifacts=scenebuilder,scenebuilder-kit
%gradle_install

%check
%gradle_check

%files -f .mfiles-%{name}
%doc LICENSE.txt

%files kit -f .mfiles-%{name}-kit

%changelog
* Thu Nov 19 2026 Ivan Khanas <xeno@altlinux.org> 11.0.6-alt1
- Initial build for ALT.
