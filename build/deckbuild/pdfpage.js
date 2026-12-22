ObjC.import('PDFKit'); ObjC.import('AppKit');
function run(argv) {
  var doc = $.PDFDocument.alloc.initWithURL($.NSURL.fileURLWithPath(argv[0]));
  var n = doc.pageCount;
  for (var k = 1; k < argv.length; k++) {
    var i = parseInt(argv[k], 10);
    var img = doc.pageAtIndex(i - 1).thumbnailOfSizeForBox($.NSMakeSize(960, 540), 0);
    var rep = $.NSBitmapImageRep.imageRepWithData(img.TIFFRepresentation);
    var data = rep.representationUsingTypeProperties($.NSBitmapImageFileTypeJPEG, $.NSDictionary.dictionary);
    data.writeToFileAtomically('pdfcheck/p' + i + '.jpg', true);
  }
  return 'pages=' + n;
}
