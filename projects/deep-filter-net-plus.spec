%global app_name deep-filter-net-plus

Name:           %{app_name}
Version:        1.0.2
Release:        1%{?dist}
Summary:        Noise suppression using deep filtering

License:        Apache-2.0
URL:            https://github.com/ismailivanov/DeepFilterNetPlus
Source0:        https://github.com/ismailivanov/DeepFilterNetPlus/archive/v%{version}/DeepFilterNetPlus-%{version}.tar.gz

ExclusiveArch:  x86_64 aarch64

BuildRequires:  cargo
BuildRequires:  gcc
BuildRequires:  ladspa-devel
BuildRequires:  pkgconf-pkg-config
BuildRequires:  python3
BuildRequires:  rust

%package ladspa
Summary:        DeepFilterNet Plus LADSPA noise suppression plugin

%description
DeepFilterNet Plus is a maintained fork of DeepFilterNet.
It removes background noise from a live microphone on Linux and cleans up recorded WAV files on Linux, macOS, and Windows.

%description ladspa
LADSPA plugin for real-time noise suppression using DeepFilterNet Plus.

%prep
%setup -q -n DeepFilterNetPlus-%{version}

%build
cargo build --jobs $(( $(nproc) / 2 )) --release -p deep_filter \
  --features bin,tract,wav-utils,transforms

cargo build --jobs $(( $(nproc) / 2 )) --release -p deep-filter-ladspa

%install
install -Dpm 0755 target/release/deep-filter \
  %{buildroot}%{_bindir}/deep-filter

install -Dpm 0755 target/release/libdeep_filter_ladspa.so \
  %{buildroot}%{_libdir}/ladspa/libdeep_filter_ladspa.so

%files
%license LICENSE
%doc README.md
%{_bindir}/deep-filter

%files ladspa
%license LICENSE
%{_libdir}/ladspa/libdeep_filter_ladspa.so
