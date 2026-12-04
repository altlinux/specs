%define _unpackaged_files_terminate_build 1

Name: slf4j2
Version: 2.0.20
Release: alt1
Summary: Simple Logging Facade for Java, version 2

License: MIT and Apache-2.0
Group: Development/Java
URL: https://www.slf4j.org/
VCS: https://github.com/qos-ch/slf4j.git
Source: %name-%version.tar
BuildArch: noarch
BuildRequires(pre): rpm-macros-java
BuildRequires: java-21-openjdk-devel
BuildRequires: javapackages-local

%description
The SLF4J version 2 API and Commons Logging bridge, installed alongside
SLF4J 1.x using versioned Maven coordinates.

%package jul
Summary: java.util.logging bridge for SLF4J 2
Group: Development/Java

%description jul
Routes messages from java.util.logging to the SLF4J 2 API.

%package jdk14
Summary: java.util.logging provider for SLF4J 2
Group: Development/Java

%description jdk14
Routes SLF4J 2 messages to java.util.logging.

%package simple
Summary: Simple logging provider for SLF4J 2
Group: Development/Java

%description simple
A configurable SLF4J 2 provider that writes messages to a stream.

%prep
%setup
cp jcl-over-slf4j/LICENSE.txt LICENSE-JCL.txt
# Standalone POMs retain runtime dependencies without the upstream build parent.
for module in slf4j-api jcl-over-slf4j jul-to-slf4j slf4j-jdk14 slf4j-simple; do
    %pom_remove_parent "$module"
    %pom_xpath_inject pom:project '<groupId>org.slf4j</groupId><version>%version</version>' "$module"
done
%pom_xpath_remove pom:build slf4j-api jcl-over-slf4j jul-to-slf4j
%pom_remove_dep org.slf4j:slf4j-jdk14 jcl-over-slf4j
%pom_remove_dep org.slf4j:slf4j-reload4j jul-to-slf4j
%pom_xpath_remove "pom:dependencies/pom:dependency[pom:scope='test']" \
    slf4j-jdk14 slf4j-simple
%pom_change_dep org.slf4j:slf4j-api org.slf4j:slf4j-api:2 \
    jcl-over-slf4j jul-to-slf4j slf4j-jdk14 slf4j-simple
%mvn_package org.slf4j:jul-to-slf4j jul
%mvn_package org.slf4j:slf4j-jdk14 jdk14
%mvn_package org.slf4j:slf4j-simple simple
# Do not provide unversioned Maven artifacts already supplied by SLF4J 1.x.
%mvn_compat_version org.slf4j:* 2
%mvn_file 'org.slf4j:{*}' %name/@1

%build
export JAVA_HOME=%_jvmdir/java-21-openjdk
export PATH="$JAVA_HOME/bin:$PATH"
for module in slf4j-api jcl-over-slf4j jul-to-slf4j slf4j-jdk14 slf4j-simple; do
    mkdir -p "$module/target/classes" "$module/target/java9"
    find "$module/src/main/java" -name '*.java' > "$module/target/sources"
    javac --release 8 -encoding UTF-8 -cp slf4j-api/target/classes \
        -d "$module/target/classes" @"$module/target/sources"
    if [ -d "$module/src/main/resources" ]; then
        cp -a "$module/src/main/resources/." "$module/target/classes/"
    fi
    mkdir -p "$module/target/classes/META-INF"
    cp "$module/LICENSE.txt" "$module/target/classes/META-INF/LICENSE.txt"
    case "$module" in
        slf4j-api) module_name=org.slf4j ;;
        jcl-over-slf4j) module_name=org.apache.commons.logging ;;
        jul-to-slf4j) module_name=jul.to.slf4j ;;
        slf4j-jdk14) module_name=org.slf4j.jul ;;
        slf4j-simple) module_name=org.slf4j.simple ;;
    esac
    javac --release 9 --module-path slf4j-api/target/slf4j-api.jar \
        --patch-module "$module_name=$module/target/classes" \
        -d "$module/target/java9" "$module/src/main/java9/module-info.java"
    printf "Manifest-Version: 1.0\nImplementation-Version: %version\n\n" \
        > "$module/target/MANIFEST.MF"
    jar --create --file "$module/target/$module.jar" \
        --manifest "$module/target/MANIFEST.MF" \
        -C "$module/target/classes" . --release 9 -C "$module/target/java9" .
    %mvn_artifact "$module/pom.xml" "$module/target/$module.jar"
done

%install
%mvn_install

%files -f .mfiles
%doc LICENSE.txt LICENSE-JCL.txt

%files jul -f .mfiles-jul

%files jdk14 -f .mfiles-jdk14

%files simple -f .mfiles-simple

%changelog
* Mon Nov 09 2026 Ivan Khanas <xeno@altlinux.org> 2.0.20-alt1
- Updated to 2.0.20.
- Build the versioned java.util.logging bridge for embedded Maven 4.
- Package the versioned java.util.logging provider for Maven Resolver.
- Build the versioned API and JCL bridge from genuine upstream history.
- Remove the unnecessary architecture exclusion.

* Wed Sep 09 2026 Vitaly Lipatov <lav@altlinux.ru> 2.0.18-alt1
- Initial build of parallel SLF4J 2 API and Commons Logging bridge.
