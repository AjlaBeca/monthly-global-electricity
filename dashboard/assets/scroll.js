window.dash_clientside = Object.assign({}, window.dash_clientside, {
  grid: {
    scrollRailToSelected(figure) {
      const meta = figure && figure.layout && figure.layout.meta;
      const rail = document.getElementById("body-ranking");
      if (!meta || !rail || meta.selected_row === null) {
        return window.dash_clientside.no_update;
      }
      const rowTop = meta.selected_row * meta.row_height;
      const isVisible =
        rowTop >= rail.scrollTop && rowTop + meta.row_height <= rail.scrollTop + rail.clientHeight;
      if (!isVisible) {
        rail.scrollTop = Math.max(0, rowTop - rail.clientHeight / 2);
      }
      return window.dash_clientside.no_update;
    },
  },
});
