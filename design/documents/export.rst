.. meta::
   :description: Export a Wunjo Design page, selection or asset as PNG, JPEG, SVG or PDF.

Export and print
================

Use :guilabel:`Advanced Export…` from the lower toolbar or File menu.
If asked whether to save before exporting, save the editable project first
if you want to keep the changes.

.. figure:: /design/images/export.webp
   :alt: Advanced Export dialog with Canvas, Selection and Assets tabs.

   Preview and configure the output before downloading it.

Choose the export scope
-----------------------

* :guilabel:`Canvas` exports whole pages. Select the pages you need and
  inspect the preview and background settings.
* :guilabel:`Selection` exports selected objects. Select those objects on
  the canvas before opening Advanced Export.
* :guilabel:`Assets` uses the export settings attached to layers or
  slices. Select an object and use :guilabel:`Add Export` in the
  Inspector's export section to set its format, scale or suffix. A slice
  lets you define the area of the page to include.

Choose the format
-----------------

* **PNG** for raster artwork with sharp edges or transparency. Check the
  output size and choose a transparent background when required.
* **JPEG** for photographs or flat backgrounds where filesize matters.
  Adjust quality and check fine text or edges in the exported image.
* **SVG** for scalable vector output on the web or in another editor.
  Review the handling of text and effects. Exporting text as curves preserves
  the glyph outlines when the receiving system lacks the font.
* **PDF** for sending a document or preparing print. Check page size,
  bleed, color settings and resolution against your printer's requirements.
  Open the final PDF before sending it.
* **HTML** for a browser-ready file when the delivery calls for HTML.
  Open it in a browser and check the output.

The File menu also offers quick export commands and :guilabel:`Print…`
for printing through the browser. Use Advanced Export when you need to
inspect scope, output dimensions or format settings. See
:doc:`../ai/chat` for options that use Smart Export.
