Name: terminal-completion-spec
Version: 0.7.0
Release: alt1

Summary: Kotlin model for JetBrains terminal completion
License: Apache-2.0
Group: Development/Java
URL: https://github.com/JetBrains/intellij-community/tree/master/plugins/terminal

Source0: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-java
BuildRequires: java-17-openjdk-devel
BuildRequires: kotlin
BuildRequires: maven-local
BuildRequires: xmvn-tools
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-serialization-unshaded)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-core-jvm)
BuildRequires: mvn(org.jetbrains.kotlinx:kotlinx-serialization-json-jvm)

%description
Kotlin models and serializers for the shell command specifications used by
the JetBrains terminal completion engine.

%prep
%setup

%build
serialization=$(xmvn-resolve org.jetbrains.kotlin:kotlin-serialization-unshaded)
classpath=$(xmvn-resolve org.jetbrains.kotlinx:kotlinx-serialization-core-jvm)
kotlinc -jvm-target 17 -module-name terminal-completion \
    -Xplugin="$serialization" -classpath "$classpath" \
    src/org/jetbrains/terminal/completion/CommandSpec.kt \
    -d completion-spec.jar

%install
%mvn_artifact pom.xml completion-spec.jar
%mvn_install

%files -f .mfiles
%doc LICENSE

%changelog
* Wed Dec 02 2026 Ivan Khanas <xeno@altlinux.org> 0.7.0-alt1
- Initial build for ALT.
