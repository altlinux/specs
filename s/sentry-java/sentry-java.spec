%define _unpackaged_files_terminate_build 1

Name: sentry-java
Version: 7.8.0
Release: alt1

Summary: Sentry SDK for Java (io.sentry:sentry core module)
License: MIT
Group: Development/Java

Url: https://github.com/getsentry/sentry-java
Vcs: https://github.com/getsentry/sentry-java

Source0: %name-%version.tar
Patch0: sentry-java-alt-build.patch

BuildRequires(pre): rpm-macros-gradle
BuildRequires: xgradle
BuildRequires: java-21-openjdk-devel
BuildRequires: mvn(org.jetbrains:annotations)

BuildArch: noarch

%description
Sentry SDK for Java: the dependency-free core module io.sentry:sentry,
used by the IntelliJ Platform diagnostics subsystem.

%prep
%setup
%patch0 -p1

# BuildConfig.java, генерируемый upstream-плагином com.github.gmazzo.buildconfig;
# в офлайн-сборке класс кладётся в исходники напрямую
mkdir -p sentry/src/main/java/io/sentry
cat > sentry/src/main/java/io/sentry/BuildConfig.java <<'EOF'
package io.sentry;

public final class BuildConfig {
  public static final String SENTRY_JAVA_SDK_NAME = "sentry.java";
  public static final String VERSION_NAME = "%version";

  private BuildConfig() {}
}
EOF

%build
# Upstream defaults (-Xmx12g) are beyond a 32-bit JVM; the library build needs nowhere near that.
sed -i 's/^org.gradle.jvmargs=.*/org.gradle.jvmargs=-Xmx1536m -XX:MaxMetaspaceSize=512m -Dfile.encoding=UTF-8/' gradle.properties
%gradle_publish --no-daemon

%install
%gradle_register --artifacts=sentry
%gradle_install

%files -f .mfiles
%doc LICENSE

%changelog
* Wed Dec 16 2026 Nazarov Denis <nenderus@altlinux.org> 7.8.0-alt1
- Initial build for ALT Linux.
