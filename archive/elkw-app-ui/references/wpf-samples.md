# ELKW WPF Samples

Use this file when the user wants implementation-ready guidance for WPF desktop interfaces.

This file is self-contained so the skill can read only one sample file for WPF and XAML work.

## Shared Semantic Tokens For WPF

The values below combine official ELKW brand colors with neutral implementation scaffolding for application surfaces.

### Core tokens

| Token | Value | Purpose |
| --- | --- | --- |
| `font.family.base` | `Sarabun` | Base UI typeface |
| `font.weight.light` | `Light` | Light support copy |
| `font.weight.regular` | `Regular` | Body text |
| `font.weight.semibold` | `SemiBold` | Labels and section titles |
| `font.weight.bold` | `Bold` | Page titles |
| `color.brand.primary` | `#8D197C` | Primary ELKW accent |
| `color.brand.deep` | `#591855` | Strong accent or anchor color |
| `color.neutral.700` | `#474F60` | Neutral structure and supporting text |
| `color.surface.canvas` | `#F5F6F8` | App background |
| `color.surface.card` | `#FFFFFF` | Card and panel background |
| `color.border.soft` | `#D8DCE2` | Quiet borders and separators |
| `color.surface.filter` | `#EEF1F4` | Quiet filter row background |
| `color.state.selected` | `#F3E7F0` | Soft selected background |
| `radius.control` | `10` | Inputs and buttons |
| `radius.card` | `12` | Cards and large panels |
| `space.4` | `16` | Base spacing |
| `space.5` | `24` | Section interior spacing |
| `space.6` | `32` | Major layout spacing |

## Base ResourceDictionary

```xml
<ResourceDictionary xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
                    xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml">

  <FontFamily x:Key="ElkwFontFamily">Sarabun</FontFamily>

  <Color x:Key="ElkwBrandPrimaryColor">#8D197C</Color>
  <Color x:Key="ElkwBrandDeepColor">#591855</Color>
  <Color x:Key="ElkwNeutral700Color">#474F60</Color>
  <Color x:Key="ElkwCanvasColor">#F5F6F8</Color>
  <Color x:Key="ElkwSurfaceColor">#FFFFFF</Color>
  <Color x:Key="ElkwBorderSoftColor">#D8DCE2</Color>
  <Color x:Key="ElkwFilterSurfaceColor">#EEF1F4</Color>
  <Color x:Key="ElkwSelectedSurfaceColor">#F3E7F0</Color>

  <SolidColorBrush x:Key="ElkwBrandPrimaryBrush" Color="{StaticResource ElkwBrandPrimaryColor}" />
  <SolidColorBrush x:Key="ElkwBrandDeepBrush" Color="{StaticResource ElkwBrandDeepColor}" />
  <SolidColorBrush x:Key="ElkwNeutral700Brush" Color="{StaticResource ElkwNeutral700Color}" />
  <SolidColorBrush x:Key="ElkwCanvasBrush" Color="{StaticResource ElkwCanvasColor}" />
  <SolidColorBrush x:Key="ElkwSurfaceBrush" Color="{StaticResource ElkwSurfaceColor}" />
  <SolidColorBrush x:Key="ElkwBorderSoftBrush" Color="{StaticResource ElkwBorderSoftColor}" />
  <SolidColorBrush x:Key="ElkwFilterSurfaceBrush" Color="{StaticResource ElkwFilterSurfaceColor}" />
  <SolidColorBrush x:Key="ElkwSelectedSurfaceBrush" Color="{StaticResource ElkwSelectedSurfaceColor}" />

  <Thickness x:Key="ElkwSpace4">16</Thickness>
  <Thickness x:Key="ElkwSpace5">24</Thickness>
  <CornerRadius x:Key="ElkwControlRadius">10</CornerRadius>
  <CornerRadius x:Key="ElkwCardRadius">12</CornerRadius>

  <Style x:Key="ElkwPageTitleText" TargetType="TextBlock">
    <Setter Property="FontFamily" Value="{StaticResource ElkwFontFamily}" />
    <Setter Property="FontSize" Value="28" />
    <Setter Property="FontWeight" Value="Bold" />
    <Setter Property="Foreground" Value="Black" />
  </Style>

  <Style x:Key="ElkwCardBorderStyle" TargetType="Border">
    <Setter Property="Background" Value="{StaticResource ElkwSurfaceBrush}" />
    <Setter Property="BorderBrush" Value="{StaticResource ElkwBorderSoftBrush}" />
    <Setter Property="BorderThickness" Value="1" />
    <Setter Property="Padding" Value="24" />
    <Setter Property="SnapsToDevicePixels" Value="True" />
  </Style>

  <Style x:Key="ElkwPrimaryButtonStyle" TargetType="Button">
    <Setter Property="FontFamily" Value="{StaticResource ElkwFontFamily}" />
    <Setter Property="FontWeight" Value="SemiBold" />
    <Setter Property="Foreground" Value="White" />
    <Setter Property="Background" Value="{StaticResource ElkwBrandPrimaryBrush}" />
    <Setter Property="Padding" Value="14,10" />
  </Style>
</ResourceDictionary>
```

## Minimal Card And Layout Sample

```xml
<Grid Background="{StaticResource ElkwCanvasBrush}">
  <Grid.RowDefinitions>
    <RowDefinition Height="Auto" />
    <RowDefinition Height="*" />
  </Grid.RowDefinitions>

  <DockPanel Margin="32,24,32,16">
    <TextBlock Style="{StaticResource ElkwPageTitleText}"
               Text="Service Planning" />
    <Button DockPanel.Dock="Right"
            Style="{StaticResource ElkwPrimaryButtonStyle}"
            Content="Create plan" />
  </DockPanel>

  <Border Grid.Row="1"
          Margin="32,0,32,32"
          Style="{StaticResource ElkwCardBorderStyle}">
    <StackPanel>
      <TextBlock FontFamily="{StaticResource ElkwFontFamily}"
                 FontSize="20"
                 FontWeight="SemiBold"
                 Text="Sunday Service" />
      <TextBlock Margin="0,8,0,0"
                 FontFamily="{StaticResource ElkwFontFamily}"
                 Foreground="{StaticResource ElkwNeutral700Brush}"
                 Text="Assign liturgy, music, volunteers, and room details." />
    </StackPanel>
  </Border>
</Grid>
```

## Planning, Table, And Filter Sample

Use this pattern for church planning tools, volunteer scheduling, room assignment, or service coordination screens.

### Structural pattern

Use this order:

1. page title and primary action
2. filter row
3. small status or summary strip
4. primary planning surface such as table, schedule list, or calendar/list hybrid

### XAML Planner Sample

```xml
<Grid Background="{StaticResource ElkwCanvasBrush}">
  <Grid.RowDefinitions>
    <RowDefinition Height="Auto" />
    <RowDefinition Height="Auto" />
    <RowDefinition Height="Auto" />
    <RowDefinition Height="*" />
  </Grid.RowDefinitions>

  <DockPanel Margin="32,24,32,16">
    <StackPanel>
      <TextBlock Style="{StaticResource ElkwPageTitleText}"
                 Text="Service Planner" />
      <TextBlock Margin="0,4,0,0"
                 FontFamily="{StaticResource ElkwFontFamily}"
                 Foreground="{StaticResource ElkwNeutral700Brush}"
                 Text="Coordinate volunteers, rooms, music, and liturgy." />
    </StackPanel>
    <Button DockPanel.Dock="Right"
            Style="{StaticResource ElkwPrimaryButtonStyle}"
            Content="New service" />
  </DockPanel>

  <Border Grid.Row="1"
          Margin="32,0,32,16"
          Padding="16"
          Background="{StaticResource ElkwFilterSurfaceBrush}"
          BorderBrush="{StaticResource ElkwBorderSoftBrush}"
          BorderThickness="1">
    <UniformGrid Columns="4">
      <ComboBox Margin="0,0,12,0" />
      <ComboBox Margin="0,0,12,0" />
      <ComboBox Margin="0,0,12,0" />
      <Button Content="Reset" />
    </UniformGrid>
  </Border>

  <StackPanel Grid.Row="2"
              Orientation="Horizontal"
              Margin="32,0,32,16">
    <Border Style="{StaticResource ElkwCardBorderStyle}" Margin="0,0,12,0">
      <StackPanel>
        <TextBlock FontFamily="{StaticResource ElkwFontFamily}" FontWeight="Bold" Text="12" />
        <TextBlock FontFamily="{StaticResource ElkwFontFamily}" Text="Upcoming services" />
      </StackPanel>
    </Border>
    <Border Style="{StaticResource ElkwCardBorderStyle}">
      <StackPanel>
        <TextBlock FontFamily="{StaticResource ElkwFontFamily}" FontWeight="Bold" Text="8" />
        <TextBlock FontFamily="{StaticResource ElkwFontFamily}" Text="Open volunteer roles" />
      </StackPanel>
    </Border>
  </StackPanel>

  <Border Grid.Row="3"
          Margin="32,0,32,32"
          Style="{StaticResource ElkwCardBorderStyle}">
    <DataGrid AutoGenerateColumns="False"
              HeadersVisibility="Column"
              CanUserAddRows="False">
      <DataGrid.Resources>
        <Style TargetType="DataGridRow">
          <Setter Property="MinHeight" Value="40" />
          <Style.Triggers>
            <Trigger Property="IsSelected" Value="True">
              <Setter Property="Background" Value="{StaticResource ElkwSelectedSurfaceBrush}" />
            </Trigger>
          </Style.Triggers>
        </Style>
      </DataGrid.Resources>
    </DataGrid>
  </Border>
</Grid>
```

## WPF Host-Only Pattern For Blazor Hybrid

Use this pattern when WPF provides the native window and app lifetime, but Razor components inside `BlazorWebView` provide the actual planning UI.

### What belongs in WPF

- window title, size, min-size, and chrome decisions
- host background and quiet frame styling
- native menus, tray integration, dialogs, or other truly native affordances when required

### What belongs in Razor and CSS

- page layout and spacing rhythm
- toolbars, filter rows, summary strips, cards, tables, and side panels
- most typography and interaction styling for the working surface

### Minimal host sample

```xml
<Window x:Class="Planner.MainWindow"
        xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
        xmlns:blazor="clr-namespace:Microsoft.AspNetCore.Components.WebView.Wpf;assembly=Microsoft.AspNetCore.Components.WebView.Wpf"
        xmlns:local="clr-namespace:Planner"
        Title="Service Planner"
        Width="1360"
        Height="840"
        MinWidth="1180"
        MinHeight="760"
        Background="{StaticResource ElkwCanvasBrush}">
  <Grid>
    <blazor:BlazorWebView HostPage="wwwroot/index.html"
                           Services="{DynamicResource services}">
      <blazor:BlazorWebView.RootComponents>
        <blazor:RootComponent Selector="#app"
                              ComponentType="{x:Type local:StartScreen}" />
      </blazor:BlazorWebView.RootComponents>
    </blazor:BlazorWebView>
  </Grid>
</Window>
```

### Desktop heuristics for host-only WPF

- Size the window so the primary data surface is visible at startup.
- Do not solve desktop layout problems with WPF resource complexity if the actual UI lives in Razor.
- Keep the WPF layer minimal unless the task explicitly needs native controls.
- If the window hosts only one embedded working surface, treat the shell like calm framing, not as a second design system.

## Usage Notes

- Treat these tokens as the WPF expression of the ELKW design system.
- If the user asks for more components, extend the ResourceDictionary first and then extend the samples.
- Keep XAML examples calm, bright, and low-noise.

## Review cues for hybrid hosts

- Check that the primary planning surface is visible without scrolling past large explanatory regions.
- Confirm that the host shell and Razor surface still feel like one ELKW application.
- When reviewing, call out any places where the desktop shell still behaves like a responsive web landing page.

## Anti-patterns

- using responsive collapse as the main strategy for a fixed desktop window
- oversized summary cards that push the work surface down
- duplicating styling logic across WPF and CSS without a shared token model
- trying to solve all layout concerns in XAML when the UI is actually implemented in Razor