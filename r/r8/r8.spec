%define _unpackaged_files_terminate_build 1

%define _mavenrepolocal %_builddir/%name-%version/published

Name: r8
Version: 9.5.29
Release: alt1

Summary: R8 optimizer and D8 dex compiler
License: BSD-3-Clause AND Apache-2.0
Group: Development/Java
URL: https://r8.googlesource.com/r8/
VCS: https://r8.googlesource.com/r8/
BuildArch: noarch

Source0: %name-%version.tar
Source1: bootstrap-sources.tar.gz
Source2: build.gradle
Source3: settings.gradle
Source4: gradle.properties
Source5: system-providers.init.gradle
Source6: check.sh
Source7: source-provenance
Source8: sdk-build.gradle
Source9: wire-gradle.properties
Source10: normal-metadata.py
Source11: r8-version.properties
Patch0: current-fastutil.patch
Patch1: androidx-jvm-publication.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: rpm-build-java
BuildRequires: java-17-openjdk-devel
BuildRequires: xgradle
BuildRequires: python3
BuildRequires: protobuf-compiler
BuildRequires: protobuf-java
BuildRequires: protobuf-java-util
BuildRequires: protobuf-parent
BuildRequires: protobuf-bom
BuildRequires: google-error-prone-parent
BuildRequires: objectweb-asm
BuildRequires: guava
BuildRequires: mvn(com.google.jimfs:jimfs)
BuildRequires: google-gson
BuildRequires: fastutil
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-gradle-plugin)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-metadata-jvm)
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-test-junit)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm)
BuildRequires: mvn(com.squareup.okio:okio-jvm)
BuildRequires: jspecify
BuildRequires: apache-commons-logging
BuildRequires: j2objc-annotations
BuildRequires: atinject-javax
BuildRequires: mvn(junit:junit)
BuildRequires: hamcrest
BuildRequires: truth
BuildRequires: mvn(com.willowtreeapps.assertk:assertk-jvm)
BuildRequires: apache-commons-codec
BuildRequires: mvn(org.apache.commons:commons-parent:pom:)
BuildRequires: mvn(org.apache:apache:pom:)
BuildRequires: mvn(org.junit:junit-bom:pom:)
BuildRequires: mvn(org.mockito:mockito-bom:pom:)
BuildRequires: apache-commons-compress
BuildRequires: apache-commons-io
BuildRequires: httpcomponents-client
BuildRequires: httpcomponents-core
BuildRequires: httpmime
BuildRequires: jaxb-api
BuildRequires: jaxb-runtime
BuildRequires: mvn(org.glassfish.jaxb:jaxb-runtime-parent:pom:)
BuildRequires: mvn(org.glassfish.jaxb:jaxb-parent:pom:)
BuildRequires: mvn(org.glassfish.jaxb:jaxb-bom-ext:pom:)
BuildRequires: mvn(org.glassfish.jaxb:jaxb-bom:pom:)
BuildRequires: mvn(org.glassfish.jaxb:jaxb-txw-parent:pom:)
BuildRequires: jdom2
BuildRequires: jetbrains-annotations
BuildRequires: kxml2
BuildRequires: netty
BuildRequires: beust-jcommander
BuildRequires: jopt-simple
BuildRequires: juniversalchardet

%description
R8 shrinks, optimizes and compiles Java bytecode to Android DEX. D8 compiles
Java bytecode to DEX. This build uses system libraries and a source-built
bootstrap of the cyclic Android SDK dependency closure.

%package bootstrap-libs
Summary: Source-built Android libraries for the R8 bootstrap cycle
Group: Development/Java

%description bootstrap-libs
Android SDK, AndroidX and Wire runtime libraries needed to break the
AGP builder, R8 and Wire Gradle plugin build cycles. These libraries use
their genuine upstream Maven coordinates.

%prep
%setup -q
tar -xzf %SOURCE1
%autopatch -p1
cp %SOURCE2 build.gradle
cp %SOURCE3 settings.gradle
cp %SOURCE4 gradle.properties
cp %SOURCE5 system-providers.init.gradle
cp %SOURCE6 check.sh
cp %SOURCE7 source-provenance
cp %SOURCE8 bootstrap/agp-sdk/build.gradle
cp %SOURCE9 bootstrap/wire/gradle.properties
subst 's/KOTLIN_2_0/KOTLIN_2_2/g' bootstrap/wire/build.gradle
python3 %SOURCE10
mkdir -p extra-resources/resources
cp bootstrap/original-inputs/api_database.ser extra-resources/resources/
cp %SOURCE11 extra-resources/r8-version.properties

if [ "$(getconf LONG_BIT)" = 32 ]; then
    for props in gradle.properties bootstrap/agp-sdk/gradle.properties bootstrap/wire/gradle.properties; do
        cat >> "$props" <<EOF

org.gradle.jvmargs=-Xmx1280m -Dfile.encoding=UTF-8
org.gradle.workers.max=1
kotlin.compiler.execution.strategy=in-process
EOF
    done
fi

%build
%gradle_publish -p bootstrap/agp-sdk \
    -PprobeRoots=aapt2-proto,common,sdk-common,layoutlib-api,zipflinger \
    :aapt2-proto:publishReleasePublicationToMavenLocal \
    :annotations:publishReleasePublicationToMavenLocal \
    :common:publishReleasePublicationToMavenLocal \
    :dvlib:publishReleasePublicationToMavenLocal \
    :layoutlib-api:publishReleasePublicationToMavenLocal \
    :protos:publishReleasePublicationToMavenLocal \
    :repository:publishReleasePublicationToMavenLocal \
    :sdk-common:publishReleasePublicationToMavenLocal \
    :sdklib:publishReleasePublicationToMavenLocal \
    :shared:publishReleasePublicationToMavenLocal \
    :zipflinger:publishReleasePublicationToMavenLocal \
    -Dmaven.repo.local="%_mavenrepolocal" \
    -Ddisable.xgradle=true -I "$PWD/system-providers.init.gradle"
%__gradle %_xgradleflags -p bootstrap/wire \
    :wire-runtime:publishJvmPublicationToMavenLocal \
    :wire-runtime:publishKotlinMultiplatformPublicationToMavenLocal \
    :annotation-jvm:publishJvmPublicationToMavenLocal \
    :collection-jvm:publishJvmPublicationToMavenLocal \
    :tracing-desktop:publishJvmPublicationToMavenLocal \
    :tracing-wire-desktop:publishJvmPublicationToMavenLocal \
    -Dmaven.repo.local="%_mavenrepolocal" \
    -Ddisable.xgradle=true -I "$PWD/system-providers.init.gradle"
%gradle_publish -Dmaven.repo.local="%_mavenrepolocal" \
    -Ddisable.xgradle=true -I system-providers.init.gradle

%install
%mvn_package com.android.tools:r8 r8
%mvn_package '*:*' r8-bootstrap-libs
%mvn_compat_version androidx.annotation:annotation-jvm 1.10.0
%mvn_compat_version androidx.collection:collection-jvm 1.6.0
%gradle_register
ADDITIONAL_OPTIONS=-Dxmvn.config.sandbox %gradle_install

%check
cd bootstrap/wire
%gradle_check :wire-runtime:jvmTest \
    -Dmaven.repo.local="%_mavenrepolocal" \
    -Ddisable.xgradle=true -I "$OLDPWD/system-providers.init.gradle"
cd ../..
bash check.sh %version

%files -f .mfiles-r8
%doc LICENSE LIBRARY-LICENSE AUTHORS

%files bootstrap-libs -f .mfiles-r8-bootstrap-libs
%doc bootstrap/notices source-provenance

%changelog
* Tue Nov 10 2026 Ivan Khanas <xeno@altlinux.org> 9.5.29-alt1
- Initial build for ALT.
