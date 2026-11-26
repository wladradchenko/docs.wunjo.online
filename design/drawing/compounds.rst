Combine, clip and mask
======================

A compound shape combines the outlines of overlapping objects. Select
two shapes and open the arrow beside :guilabel:`Create Compound Shape`
in the lower toolbar. Compare the result in the canvas and the resulting
structure in Layers.

.. list-table::
   :header-rows: 1
   :widths: 26 74

   * - Operation
     - Result
   * - Union
     - Keeps the areas covered by either shape.
   * - Subtract
     - Cuts the upper shape from the shape below. Check the layer order
       before applying it.
   * - Intersect
     - Keeps the shared area.
   * - Difference
     - Keeps the areas outside the overlap.

Use clipping to keep artwork visible inside another object's outline,
such as a photo inside a circle. With the artwork and clipping shape
selected, use :guilabel:`Clip` in the lower toolbar and check the
resulting parent and child in Layers. You can adjust the contents inside
the clipping shape. Use :guilabel:`Mask with Shape` from the relevant
Modify or context menu when the mask workflow suits your design.
