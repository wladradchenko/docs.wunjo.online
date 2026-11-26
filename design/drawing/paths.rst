.. meta::
   :description: Draw and edit straight and curved paths in Wunjo Design.

Draw paths and edit nodes
=========================

Use the arrow beside :guilabel:`Path` in the upper toolbar to find
:guilabel:`Pen`, :guilabel:`Bezigon` and :guilabel:`Freehand`.
A path connects anchor points with straight or curved segments.

Draw with the Pen
-----------------

#. Press :kbd:`P` or choose :guilabel:`Pen`.
#. Click to place a corner point. Click and drag to place a point with
   direction handles. Longer handles influence a greater part of the
   curve. Their direction sets the tangent at the point.
#. Click the first point to close the outline, or press :kbd:`Esc` to
   finish an open path.

.. figure:: /design/images/pen.webp
   :alt: An open path being drawn with the Pen tool and its Bézier handles visible.

   Click for a corner and drag for a curve.

Use :guilabel:`Bezigon` to construct a curve with the tool's automatic
point behavior. Use :guilabel:`Freehand` when you want to sketch a
continuous path by dragging.

Refine the outline
------------------

Press :kbd:`D` for :guilabel:`Subselect`. Click an anchor point and drag
it to change its position. Drag its handles to reshape the adjoining
segments. The point's joint type determines whether the handles work
together or independently. A straight joint makes a corner. A mirrored
joint uses opposing handles of equal length.

.. figure:: /design/images/nodes.webp
   :alt: A selected anchor point on a curved path in Wunjo Design.

   With Subselect active, inspect the point and its direction handles.

Use the path commands in the Modify menu to join or split paths, simplify
a path with too many points, or offset an outline. The :guilabel:`Knife`
tool cuts through a shape where you draw the cut. To turn the visible
width of a border into filled geometry, use :guilabel:`Vectorize Border`.
Check overlapping fills after a conversion or cut.
