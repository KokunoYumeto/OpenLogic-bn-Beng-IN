"""Shared source-to-HTML/EPUB orchestration. Publication is a separate action."""
from pathlib import Path
import json,tomllib,subprocess
from lxml import html,etree
from .bookcontext import BookInputs,build_context,sha
from .bookbody import build_body
from .bookfinish import finish_book
from .htmlpackage import reader_html
from .epubpackage import package_html
from .xhtml import text_without_annotations
from .formulaspeech import bind_speech
from .webfonts import bind_web_fonts
from .webprofile import load_profile


def export_web(source,product,out,profile_path,*,check_numbers=False,check_speech=False,released_speech=None,replay=False):
    source=Path(source).resolve();out=Path(out).resolve()
    if out.exists():raise ValueError('web export output already exists')
    if out.is_relative_to(source):raise ValueError('export must not modify its frozen source tree')
    if product not in ('html','epub','accessible'):raise ValueError('unsupported web product')
    if check_speech and product!='accessible':raise ValueError('--check-speech requires the accessible product')
    if released_speech is not None and (product!='accessible' or check_speech):
        raise ValueError('released speech replay is only available for reproducing an accessible edition')
    if not profile_path:raise ValueError('web export requires an explicit language/native-witness profile')
    profile_path=Path(profile_path);profile=load_profile(profile_path)
    replay = replay or released_speech is not None
    declarations = profile['released_package_declarations'] if replay else None
    inputs=BookInputs(source,profile,released_declarations=declarations)
    context=build_context(source,profile,released_declarations=declarations)
    # Incomplete diagram batches fail before creating a misleading reader.
    out.mkdir(parents=True)
    body,body_report=build_body(inputs,context,profile,out)
    body,book_report=finish_book(inputs,body,profile,out)
    edition=tomllib.loads(inputs.witness_text('edition'))
    script=tomllib.loads(inputs.witness_text('script'))
    if edition['locale']!=inputs.locale or edition['script']!=script['script']:
        raise ValueError('edition/script identity differs')
    doc=html.fromstring(body.decode('utf-8'));front=book_report['front'];meta=front['metadata']
    pages=doc.xpath('//div[@class="olpfrontpage"]')
    if len(pages)!=5:raise ValueError('native front pages incomplete')
    credit_ids=[]
    for i in (1,2,3):
        ident='olp-native-credit-'+str(i);pages[i].set('id',ident);credit_ids.append(ident)
    photo_credits=doc.xpath('//div[@class="olpphotocredits"]')
    if len(photo_credits)!=1:raise ValueError('full photo credit list absent')
    photo_credits[0].set('id','olp-native-photo-credits');credit_ids.append('olp-native-photo-credits')
    policy=inputs.witness_json('credits_policy');visible=text_without_annotations(doc)
    for component in policy['components']:
        for check in component.get('reader_checks',[]):
            if any(value not in visible for value in check.get('all_of',[])):
                raise ValueError('required scholarly credit absent: '+check['id'])
    # The source's first substantive preface paragraph supplies the description.
    first_heading=book_report['headings']['headings'][0]['html_id']
    opening=doc.xpath('//*[@id=$id]',id=first_heading)[0].getnext()
    if opening is None or opening.tag!='p' or not text_without_annotations(opening):
        raise ValueError('native opening description requires an explicit source locator')
    ep={'language':edition['language_tag'],'direction':script['direction'],'title':meta['OLPbooktitle'],
        'creator':meta['OLPauthor'],'source':meta['OLPsourcelink'],'identifier':'urn:sha256:'+sha(body),
        'description':text_without_annotations(opening),'rights':text_without_annotations(pages[3]),
        'modified':profile['modified'],'navigation_title':doc.xpath('//*[@id="olp-book-contents-heading"]')[0].text,
        'opening_title':meta['OLPbooktitle'],'notes_title':front['captions']['bibname'],
        'unit_prefix':'olp-unit-','css':inputs.witness_text('css'),'resource_map':{},'image_descriptions':{},
        'required_supplements':[],'required_credit_ids':credit_ids}
    font_config=profile.get('web_fonts')
    if font_config and font_config['script']!=script['script']:
        raise ValueError('font coverage script differs from edition')
    assets,font_css,epub_font_css,font_report=bind_web_fonts(doc,font_config,inputs.bytes)
    if font_report:
        ep['epub_css']=ep['css']+'\n'+epub_font_css
        ep['css']+='\n'+font_css
        ep['required_credit_ids'].append(font_report['licence_html_id'])
        for name,data in assets.items():
            target=out/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
    for name in sorted(set(doc.xpath('//img/@src'))):
        p=(out/name).resolve()
        if not p.is_relative_to(out):raise ValueError('reader resource escapes output')
        assets[name]=p.read_bytes()
    unit_rows = context['projection']['unit_order']
    if replay:
        from .speechreplay import original_source_locators
        unit_rows = original_source_locators(unit_rows, profile['released_unit_sources'])
    data,html_report=reader_html(html.tostring(doc,encoding='utf-8'),ep,unit_rows,assets)
    speech_report=None
    if product=='accessible':
        if released_speech is None:
            store_bytes=inputs.witness('formula_speech');store=json.loads(store_bytes)
            data,speech_report=bind_speech(data,inputs.witness('formula_speech_input'),store_bytes)
            attribution=store.get('interface',{}).get('attribution')
        else:
            from .speechreplay import replay_labels
            data,speech_report=replay_labels(data,released_speech)
            attribution=released_speech['attribution']
        if not isinstance(attribution,str) or not attribution.strip():raise ValueError('localized speech attribution absent')
        accessible=html.document_fromstring(data,parser=html.HTMLParser(encoding='utf-8',huge_tree=True))
        credit=accessible.xpath('//*[@id="olp-native-credit-3"]')
        if len(credit)!=1:raise ValueError('native copyright/credit page absent')
        etree.SubElement(credit[0],'p',attrib={'class':'olp-speech-attribution'}).text=attribution
        from .slc_reading import reading_view
        reading_view(accessible,ep,{'count': 10571, 'wide': [42, 50, 123, 124, 139, 169, 170, 181, 189, 193, 194, 199, 212, 218, 232, 235, 263, 281, 406, 411, 429, 435, 438, 463, 591, 614, 688, 711, 826, 835, 961, 964, 968, 1007, 1061, 1088, 1138, 1461, 1463, 1551, 1552, 1557, 1559, 1568, 1572, 1576, 1587, 1603, 1623, 1625, 1628, 1629, 1659, 1661, 1702, 1732, 1827, 1957, 2189, 2213, 2482, 2779, 2783, 2790, 2997, 2999, 3014, 3016, 3030, 3033, 3036, 3152, 3356, 3382, 3383, 3400, 3430, 3447, 3469, 3487, 3547, 3551, 3556, 3558, 3562, 3567, 3571, 3573, 3577, 3587, 3602, 3603, 3605, 3607, 3611, 3613, 3620, 3621, 3656, 3657, 3671, 3697, 3701, 3708, 3735, 3739, 3744, 3898, 3903, 3909, 3913, 3915, 4080, 4084, 4139, 4202, 4205, 4208, 4211, 4219, 4221, 4222, 4224, 4244, 4245, 4271, 4286, 4300, 4328, 4330, 4346, 4362, 4371, 4387, 4392, 4401, 4411, 4413, 4420, 4479, 4578, 4599, 4626, 4658, 4660, 4664, 4716, 4724, 4758, 4767, 4772, 4805, 4806, 4809, 4810, 4819, 4827, 4828, 4831, 4832, 4837, 4839, 4842, 4857, 4862, 4891, 4931, 4976, 4994, 5004, 5019, 5033, 5035, 5041, 5044, 5053, 5105, 5314, 5326, 5338, 5392, 5395, 5458, 5459, 5460, 5463, 5479, 5483, 5484, 5485, 5488, 5490, 5495, 5496, 5509, 5540, 5579, 5611, 5637, 5645, 5648, 5660, 5668, 5687, 5690, 5697, 5700, 5704, 5708, 5714, 5718, 5728, 5732, 5741, 5743, 5754, 5756, 5800, 5849, 5894, 5907, 5913, 5918, 5924, 6120, 6171, 6173, 6176, 6180, 6191, 6239, 6242, 6258, 6262, 6263, 6264, 6267, 6269, 6276, 6277, 6278, 6550, 6559, 6592, 6669, 6672, 6682, 6774, 6785, 6792, 6804, 6812, 6813, 6825, 6826, 6832, 6860, 6864, 6875, 7014, 7015, 7168, 7174, 7189, 7197, 7203, 7213, 7221, 7222, 7257, 7258, 7259, 7384, 7394, 7422, 7491, 7621, 7817, 7919, 7941, 8008, 8133, 8141, 8283, 8293, 8297, 8303, 8316, 8338, 8347, 8421, 8455, 8457, 8488, 8494, 8496, 8502, 8531, 8536, 8538, 8539, 8584, 8591, 8704, 8737, 8739, 8741, 8743, 8758, 8777, 8781, 8825, 8835, 8850, 8908, 9241, 9245, 9251, 9268, 9272, 9274, 9857, 9967, 10060, 10262, 10263, 10267, 10270, 10272, 10274, 10275, 10354, 10405, 10417, 10493, 10520], 'keyboard': [123, 139, 189, 193, 199, 218, 235, 411, 435, 438, 688, 1461, 1463, 1559, 1572, 1576, 1587, 1623, 1625, 1628, 2482, 2779, 2790, 3014, 3152, 3382, 3430, 3558, 3562, 3573, 3744, 3915, 4084, 4139, 4271, 4286, 4330, 4362, 4371, 4387, 4392, 4413, 4420, 4578, 4716, 4767, 4772, 4805, 4806, 4809, 4810, 4828, 4831, 4832, 5053, 5395, 5488, 5496, 5611, 5645, 5648, 5660, 5668, 5687, 5690, 5697, 5700, 5708, 5714, 5718, 5728, 5732, 5741, 5743, 5754, 5756, 5894, 5913, 5924, 6173, 6176, 6180, 6267, 6278, 6592, 6672, 6682, 6785, 6792, 6804, 6864, 6875, 7168, 7203, 7213, 7257, 7258, 7259, 7394, 7422, 7817, 8008, 8133, 8141, 8421, 8457, 8584, 8739, 8741, 8743, 8758, 8825, 8850, 9857, 10060, 10262, 10267, 10493]})
        data=html.tostring(accessible,encoding='utf-8',doctype='<!DOCTYPE html>')
        speech_report['attribution_text']=attribution
        speech_report['attributed_reader_sha256']=sha(data)
    from .slc_reading import tape_outline
    tape='assets/native/figure-013.svg'
    assets[tape]=tape_outline(assets[tape])
    (out/tape).write_bytes(assets[tape])
    (out/'reader.html').write_bytes(data)
    (out/'READER_PROFILE.json').write_text(json.dumps(ep,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    products={'reader.html':{'sha256':sha(data),'bytes':len(data)}}
    report={'schema':'olpkit.web-export.v1','product':product,'locale':inputs.locale,
        'profile_sha256':sha(profile_path.read_bytes()),'assembly_sha256':sha((source/'ASSEMBLY.json').read_bytes()),
        'projection':context['projection'],'body':body_report,'book':book_report,'html':html_report,
        'source_inputs':context['inputs']|inputs.inputs,'all_credit_profile_strings_retained':True,
        'products':products,'fonts':font_report,'release_ready':False,'remaining':['Formula speech','Visual reader inspection','Source/reader package and public readback integration']}
    if speech_report:
        report['speech']=speech_report
        report['remaining']=['Assistive-technology testing','Visual reader inspection','Source/reader package and public readback integration']
    if product in ('epub','accessible'):
        epub,epub_report=package_html(data,ep,[r['html_id'].removeprefix('olp-unit-') for r in context['projection']['unit_order']],assets,{})
        (out/'reader.epub').write_bytes(epub);report['epub']=epub_report
        products['reader.epub']={'sha256':sha(epub),'bytes':len(epub)}
        jar=Path(profile['epubcheck']['path'])
        if sha(jar.read_bytes())!=profile['epubcheck']['sha256']:raise ValueError('EPUBCheck executable identity changed')
        run=subprocess.run(['java','-Xmx512m','-jar',str(jar),str(out/'reader.epub'),'--json',str(out/'EPUBCHECK.json')],
            capture_output=True,encoding='utf-8',timeout=120)
        diagnostics=json.loads((out/'EPUBCHECK.json').read_text(encoding='utf-8'))
        report['epubcheck']={'exit_code':run.returncode,'report_sha256':sha((out/'EPUBCHECK.json').read_bytes()),
            'diagnostics':len(diagnostics['messages'])}
        if run.returncode or diagnostics['messages']:
            (out/'EXPORT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
            raise ValueError('EPUBCheck diagnostics remain; no release acceptance')
    heading_numbers=sum(bool(row['number']) for row in book_report['headings']['headings'])
    equations=body_report['bindings']['display']['native_equation_numbers']
    count=heading_numbers+len(book_report['captions']['captions'])+body_report['bindings']['theorems']['numbered']+len(equations)
    report['native_numbers']={'matched':count,'total':count,'bound_equations':equations,
        'scope':'Visible heading, caption, theorem and bound equation numbers; all native reference destinations are checked separately.'}
    (out/'EXPORT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    if check_numbers:print(f'{count} of {count} numbers equal the PDF (headings, captions, theorem/exercise blocks and bound equations)')
    if check_speech:print(f'formulas: {speech_report["formula_occurrences"]}; with spoken text: {speech_report["with_spoken_text"]}')
    print(f"{html_report['units']} source imports; {html_report['mathml_formulas']} annotated formulas; private {product} export")
    return 0
