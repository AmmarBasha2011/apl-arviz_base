"""مولّد تلقائياً — مكتبة arviz_base لـ APL.

مكتبة arviz_base للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية arviz_base، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARVIZ_BASE_FUNCS = {
    "ارفيز_أساس_أساس_جينيرات_ديمس_كوردس": "arviz_base.base.generate_dims_coords",
    "ارفيز_أساس_أساس_ريكويريس": "arviz_base.base.requires",
    "ارفيز_أساس_أساس_قاموس_إلى_داتاسيت": "arviz_base.base.dict_to_dataset",
    "ارفيز_أساس_أساس_ماك_اترس": "arviz_base.base.make_attrs",
    "ارفيز_أساس_أساس_نداري_إلى_داتاري": "arviz_base.base.ndarray_to_dataarray",
    "ارفيز_أساس_أساس_ينفير_ستان_دتيبيس": "arviz_base.base.infer_stan_dtypes",
    "ارفيز_أساس_ترانسفورم_جلب_ونكونسترينيد_سامبليس": "arviz_base.transform.get_unconstrained_samples",
    "ارفيز_أساس_داتاسيتس_امسح_بيانات_هوم": "arviz_base.datasets.clear_data_home",
    "ارفيز_أساس_داتاسيتس_جلب_بيانات_هوم": "arviz_base.datasets.get_data_home",
    "ارفيز_أساس_داتاسيتس_حمّل_ارفيز_بيانات": "arviz_base.datasets.load_arviz_data",
    "ارفيز_أساس_داتاسيتس_ريموت_ملف_ميتاداتا": "arviz_base.datasets.RemoteFileMetadata",
    "ارفيز_أساس_داتاسيتس_قائمة_داتاسيتس": "arviz_base.datasets.list_datasets",
    "ارفيز_أساس_داتاسيتس_لوكال_ملف_ميتاداتا": "arviz_base.datasets.LocalFileMetadata",
    "ارفيز_أساس_ركبارامس_اقرأ_ركفيل": "arviz_base.rcparams.read_rcfile",
    "ارفيز_أساس_ركبارامس_جلب_ارفيز_ركفيل": "arviz_base.rcparams.get_arviz_rcfile",
    "ارفيز_أساس_ركبارامس_رك_بارامس": "arviz_base.rcparams.RcParams",
    "ارفيز_أساس_ركبارامس_رك_بارامس_2": "arviz_base.rcparams.rc_params",
    "ارفيز_أساس_ركبارامس_رك_بارامس_اسحب": "arviz_base.rcparams.RcParams.pop",
    "ارفيز_أساس_ركبارامس_رك_بارامس_اسحب_عنصراً": "arviz_base.rcparams.RcParams.popitem",
    "ارفيز_أساس_ركبارامس_رك_بارامس_امسح": "arviz_base.rcparams.RcParams.clear",
    "ارفيز_أساس_ركبارامس_رك_بارامس_انسخ": "arviz_base.rcparams.RcParams.copy",
    "ارفيز_أساس_ركبارامس_رك_بارامس_جد_كل": "arviz_base.rcparams.RcParams.find_all",
    "ارفيز_أساس_ركبارامس_رك_بارامس_ضبط_افتراضي": "arviz_base.rcparams.RcParams.setdefault",
    "ارفيز_أساس_ركبارامس_رك_كونتيكست": "arviz_base.rcparams.rc_context",
    "ارفيز_أساس_ركبارامس_ماك_يتيرابل_فاليداتور": "arviz_base.rcparams.make_iterable_validator",
    "ارفيز_أساس_ريورج_داتاسيت_إلى_داتاري": "arviz_base.reorg.dataset_to_dataarray",
    "ارفيز_أساس_ريورج_داتاسيت_إلى_داتافرام": "arviz_base.reorg.dataset_to_dataframe",
    "ارفيز_أساس_ريورج_ريفيرينسيس_إلى_داتاسيت": "arviz_base.reorg.references_to_dataset",
    "ارفيز_أساس_ريورج_يكسبلود_داتاسيت_ديمس": "arviz_base.reorg.explode_dataset_dims",
    "ارفيز_أساس_ريورج_يكستراكت": "arviz_base.reorg.extract",
    "ارفيز_أساس_سيل_وتيلس_كساري_إلى_نداري": "arviz_base.sel_utils.xarray_to_ndarray",
    "ارفيز_أساس_سيل_وتيلس_كساري_سيل_تكرار": "arviz_base.sel_utils.xarray_sel_iter",
    "ارفيز_أساس_سيل_وتيلس_كساري_فار_تكرار": "arviz_base.sel_utils.xarray_var_iter",
    "ارفيز_أساس_كونفيرتيرس_كونفيرت_إلى_داتاتري": "arviz_base.converters.convert_to_datatree",
    "ارفيز_أساس_كونفيرتيرس_كونفيرت_إلى_داتاسيت": "arviz_base.converters.convert_to_dataset",
    "ارفيز_أساس_لابيلس_أساس_لابيلير": "arviz_base.labels.BaseLabeller",
    "ارفيز_أساس_لابيلس_أساس_لابيلير_ديم_كورد_إلى_نص": "arviz_base.labels.BaseLabeller.dim_coord_to_str",
    "ارفيز_أساس_لابيلس_أساس_لابيلير_سيل_إلى_نص": "arviz_base.labels.BaseLabeller.sel_to_str",
    "ارفيز_أساس_لابيلس_أساس_لابيلير_فار_اسم_إلى_نص": "arviz_base.labels.BaseLabeller.var_name_to_str",
    "ارفيز_أساس_لابيلس_أساس_لابيلير_فار_ب_إلى_نص": "arviz_base.labels.BaseLabeller.var_pp_to_str",
    "ارفيز_أساس_لابيلس_أساس_لابيلير_ماك_ب_لابيل": "arviz_base.labels.BaseLabeller.make_pp_label",
    "ارفيز_أساس_لابيلس_أساس_لابيلير_ماك_لابيل_فلات": "arviz_base.labels.BaseLabeller.make_label_flat",
    "ارفيز_أساس_لابيلس_أساس_لابيلير_ماك_لابيل_فيرت": "arviz_base.labels.BaseLabeller.make_label_vert",
    "ارفيز_أساس_لابيلس_ديم_كورد_لابيلير": "arviz_base.labels.DimCoordLabeller",
    "ارفيز_أساس_لابيلس_ديم_كورد_لابيلير_ديم_كورد_إلى_نص": "arviz_base.labels.DimCoordLabeller.dim_coord_to_str",
    "ارفيز_أساس_لابيلس_ديم_يدكس_لابيلير": "arviz_base.labels.DimIdxLabeller",
    "ارفيز_أساس_لابيلس_ديم_يدكس_لابيلير_ديم_كورد_إلى_نص": "arviz_base.labels.DimIdxLabeller.dim_coord_to_str",
    "ارفيز_أساس_لابيلس_طبّق_لابيلير": "arviz_base.labels.MapLabeller",
    "ارفيز_أساس_لابيلس_طبّق_لابيلير_ديم_كورد_إلى_نص": "arviz_base.labels.MapLabeller.dim_coord_to_str",
    "ارفيز_أساس_لابيلس_طبّق_لابيلير_فار_اسم_إلى_نص": "arviz_base.labels.MapLabeller.var_name_to_str",
    "ارفيز_أساس_لابيلس_لابيلير": "arviz_base.labels.Labeller",
    "ارفيز_أساس_لابيلس_لابيلير_ماك_لابيل_فلات": "arviz_base.labels.Labeller.make_label_flat",
    "ارفيز_أساس_لابيلس_لابيلير_ماك_لابيل_فيرت": "arviz_base.labels.Labeller.make_label_vert",
    "ارفيز_أساس_لابيلس_ميكس_لابيليرس": "arviz_base.labels.mix_labellers",
    "ارفيز_أساس_لابيلس_نو_فار_لابيلير": "arviz_base.labels.NoVarLabeller",
    "ارفيز_أساس_لابيلس_نو_فار_لابيلير_فار_اسم_إلى_نص": "arviz_base.labels.NoVarLabeller.var_name_to_str",
    "ارفيز_أساس_لابيلس_يدكس_لابيلير": "arviz_base.labels.IdxLabeller",
    "ارفيز_أساس_لابيلس_يدكس_لابيلير_ديم_كورد_إلى_نص": "arviz_base.labels.IdxLabeller.dim_coord_to_str",
    "ارفيز_أساس_وتيلس_يكسباند_ديمس": "arviz_base.utils.expand_dims",
    "ارفيز_أساس_يو_بيستان_بي_ستان_كونفيرتير": "arviz_base.io_pystan.PyStanConverter",
    "ارفيز_أساس_يو_بيستان_بي_ستان_كونفيرتير_إلى_داتاتري": "arviz_base.io_pystan.PyStanConverter.to_datatree",
    "ارفيز_أساس_يو_بيستان_بي_ستان_كونفيرتير_بريديكتيونس_إلى_كساري": "arviz_base.io_pystan.PyStanConverter.predictions_to_xarray",
    "ارفيز_أساس_يو_بيستان_بي_ستان_كونفيرتير_بريديكتيونس_كونستانت_بيانات_إلى_كساري": "arviz_base.io_pystan.PyStanConverter.predictions_constant_data_to_xarray",
    "ارفيز_أساس_يو_بيستان_بي_ستان_كونفيرتير_بريور_إلى_كساري": "arviz_base.io_pystan.PyStanConverter.prior_to_xarray",
    "ارفيز_أساس_يو_بيستان_بي_ستان_كونفيرتير_بريور_بريديكتيف_إلى_كساري": "arviz_base.io_pystan.PyStanConverter.prior_predictive_to_xarray",
    "ارفيز_أساس_يو_بيستان_بي_ستان_كونفيرتير_بوستيريور_إلى_كساري": "arviz_base.io_pystan.PyStanConverter.posterior_to_xarray",
    "ارفيز_أساس_يو_بيستان_بي_ستان_كونفيرتير_بوستيريور_بريديكتيف_إلى_كساري": "arviz_base.io_pystan.PyStanConverter.posterior_predictive_to_xarray",
    "ارفيز_أساس_يو_بيستان_بي_ستان_كونفيرتير_سجل_ليكيليهود_إلى_كساري": "arviz_base.io_pystan.PyStanConverter.log_likelihood_to_xarray",
    "ارفيز_أساس_يو_بيستان_بي_ستان_كونفيرتير_عينة_إحصاءات_إلى_كساري": "arviz_base.io_pystan.PyStanConverter.sample_stats_to_xarray",
    "ارفيز_أساس_يو_بيستان_بي_ستان_كونفيرتير_عينة_إحصاءات_بريور_إلى_كساري": "arviz_base.io_pystan.PyStanConverter.sample_stats_prior_to_xarray",
    "ارفيز_أساس_يو_بيستان_بي_ستان_كونفيرتير_كونستانت_بيانات_إلى_كساري": "arviz_base.io_pystan.PyStanConverter.constant_data_to_xarray",
    "ارفيز_أساس_يو_بيستان_بي_ستان_كونفيرتير_وبسيرفيد_بيانات_إلى_كساري": "arviz_base.io_pystan.PyStanConverter.observed_data_to_xarray",
    "ارفيز_أساس_يو_بيستان_جلب_اترس": "arviz_base.io_pystan.get_attrs",
    "ارفيز_أساس_يو_بيستان_جلب_دراوس": "arviz_base.io_pystan.get_draws",
    "ارفيز_أساس_يو_بيستان_جلب_عينة_إحصاءات": "arviz_base.io_pystan.get_sample_stats",
    "ارفيز_أساس_يو_بيستان_فروم_بيستان": "arviz_base.io_pystan.from_pystan",
    "ارفيز_أساس_يو_بيستان_ينفير_دتيبيس": "arviz_base.io_pystan.infer_dtypes",
    "ارفيز_أساس_يو_قاموس_فروم_قاموس": "arviz_base.io_dict.from_dict",
    "ارفيز_أساس_يو_كمدستانبي_فروم_كمدستانبي": "arviz_base.io_cmdstanpy.from_cmdstanpy",
    "ارفيز_أساس_يو_كمدستانبي_كمد_ستان_بي_كونفيرتير": "arviz_base.io_cmdstanpy.CmdStanPyConverter",
    "ارفيز_أساس_يو_كمدستانبي_كمد_ستان_بي_كونفيرتير_إحصاءات_إلى_كساري": "arviz_base.io_cmdstanpy.CmdStanPyConverter.stats_to_xarray",
    "ارفيز_أساس_يو_كمدستانبي_كمد_ستان_بي_كونفيرتير_إلى_داتاتري": "arviz_base.io_cmdstanpy.CmdStanPyConverter.to_datatree",
    "ارفيز_أساس_يو_كمدستانبي_كمد_ستان_بي_كونفيرتير_بريديكتيف_إلى_كساري": "arviz_base.io_cmdstanpy.CmdStanPyConverter.predictive_to_xarray",
    "ارفيز_أساس_يو_كمدستانبي_كمد_ستان_بي_كونفيرتير_بريديكتيونس_إلى_كساري": "arviz_base.io_cmdstanpy.CmdStanPyConverter.predictions_to_xarray",
    "ارفيز_أساس_يو_كمدستانبي_كمد_ستان_بي_كونفيرتير_بريديكتيونس_كونستانت_بيانات_إلى_كساري": "arviz_base.io_cmdstanpy.CmdStanPyConverter.predictions_constant_data_to_xarray",
    "ارفيز_أساس_يو_كمدستانبي_كمد_ستان_بي_كونفيرتير_بريور_إلى_كساري": "arviz_base.io_cmdstanpy.CmdStanPyConverter.prior_to_xarray",
    "ارفيز_أساس_يو_كمدستانبي_كمد_ستان_بي_كونفيرتير_بريور_بريديكتيف_إلى_كساري": "arviz_base.io_cmdstanpy.CmdStanPyConverter.prior_predictive_to_xarray",
    "ارفيز_أساس_يو_كمدستانبي_كمد_ستان_بي_كونفيرتير_بوستيريور_إلى_كساري": "arviz_base.io_cmdstanpy.CmdStanPyConverter.posterior_to_xarray",
    "ارفيز_أساس_يو_كمدستانبي_كمد_ستان_بي_كونفيرتير_بوستيريور_بريديكتيف_إلى_كساري": "arviz_base.io_cmdstanpy.CmdStanPyConverter.posterior_predictive_to_xarray",
    "ارفيز_أساس_يو_كمدستانبي_كمد_ستان_بي_كونفيرتير_سجل_ليكيليهود_إلى_كساري": "arviz_base.io_cmdstanpy.CmdStanPyConverter.log_likelihood_to_xarray",
    "ارفيز_أساس_يو_كمدستانبي_كمد_ستان_بي_كونفيرتير_عينة_إحصاءات_إلى_كساري": "arviz_base.io_cmdstanpy.CmdStanPyConverter.sample_stats_to_xarray",
    "ارفيز_أساس_يو_كمدستانبي_كمد_ستان_بي_كونفيرتير_عينة_إحصاءات_بريور_إلى_كساري": "arviz_base.io_cmdstanpy.CmdStanPyConverter.sample_stats_prior_to_xarray",
    "ارفيز_أساس_يو_كمدستانبي_كمد_ستان_بي_كونفيرتير_كونستانت_بيانات_إلى_كساري": "arviz_base.io_cmdstanpy.CmdStanPyConverter.constant_data_to_xarray",
    "ارفيز_أساس_يو_كمدستانبي_كمد_ستان_بي_كونفيرتير_وبسيرفيد_بيانات_إلى_كساري": "arviz_base.io_cmdstanpy.CmdStanPyConverter.observed_data_to_xarray",
    "ارفيز_أساس_يو_نومبيرو_SVI_غلاف": "arviz_base.io_numpyro.SVIWrapper",
    "ارفيز_أساس_يو_نومبيرو_SVI_غلاف_جلب_سامبليس": "arviz_base.io_numpyro.SVIWrapper.get_samples",
    "ارفيز_أساس_يو_نومبيرو_SVI_غلاف_جلب_يكسترا_فيلدس": "arviz_base.io_numpyro.SVIWrapper.get_extra_fields",
    "ارفيز_أساس_يو_نومبيرو_فروم_نومبيرو": "arviz_base.io_numpyro.from_numpyro",
    "ارفيز_أساس_يو_نومبيرو_فروم_نومبيرو_سفي": "arviz_base.io_numpyro.from_numpyro_svi",
    "ارفيز_أساس_يو_نومبيرو_نوم_بيرو_كونفيرتير": "arviz_base.io_numpyro.NumPyroConverter",
    "ارفيز_أساس_يو_نومبيرو_نوم_بيرو_كونفيرتير_إلى_داتاتري": "arviz_base.io_numpyro.NumPyroConverter.to_datatree",
    "ارفيز_أساس_يو_نومبيرو_نوم_بيرو_كونفيرتير_بريديكتيونس_إلى_كساري": "arviz_base.io_numpyro.NumPyroConverter.predictions_to_xarray",
    "ارفيز_أساس_يو_نومبيرو_نوم_بيرو_كونفيرتير_بريديكتيونس_كونستانت_بيانات_إلى_كساري": "arviz_base.io_numpyro.NumPyroConverter.predictions_constant_data_to_xarray",
    "ارفيز_أساس_يو_نومبيرو_نوم_بيرو_كونفيرتير_بريورس_إلى_كساري": "arviz_base.io_numpyro.NumPyroConverter.priors_to_xarray",
    "ارفيز_أساس_يو_نومبيرو_نوم_بيرو_كونفيرتير_بوستيريور_إلى_كساري": "arviz_base.io_numpyro.NumPyroConverter.posterior_to_xarray",
    "ارفيز_أساس_يو_نومبيرو_نوم_بيرو_كونفيرتير_بوستيريور_بريديكتيف_إلى_كساري": "arviz_base.io_numpyro.NumPyroConverter.posterior_predictive_to_xarray",
    "ارفيز_أساس_يو_نومبيرو_نوم_بيرو_كونفيرتير_ترانسلات_بوستيريور_بريديكتيف_قاموس_إلى_كساري": "arviz_base.io_numpyro.NumPyroConverter.translate_posterior_predictive_dict_to_xarray",
    "ارفيز_أساس_يو_نومبيرو_نوم_بيرو_كونفيرتير_سجل_ليكيليهود_إلى_كساري": "arviz_base.io_numpyro.NumPyroConverter.log_likelihood_to_xarray",
    "ارفيز_أساس_يو_نومبيرو_نوم_بيرو_كونفيرتير_عينة_إحصاءات_إلى_كساري": "arviz_base.io_numpyro.NumPyroConverter.sample_stats_to_xarray",
    "ارفيز_أساس_يو_نومبيرو_نوم_بيرو_كونفيرتير_كونستانت_بيانات_إلى_كساري": "arviz_base.io_numpyro.NumPyroConverter.constant_data_to_xarray",
    "ارفيز_أساس_يو_نومبيرو_نوم_بيرو_كونفيرتير_وبسيرفيد_بيانات_إلى_كساري": "arviz_base.io_numpyro.NumPyroConverter.observed_data_to_xarray",
    "ارفيز_أساس_يو_نومبيرو_نوم_بيرو_كونفيرتير_ينفير_بريد_ديمس": "arviz_base.io_numpyro.NumPyroConverter.infer_pred_dims",
    "ارفيز_أساس_يو_نومبيرو_نوم_بيرو_كونفيرتير_ينفير_ديمس": "arviz_base.io_numpyro.NumPyroConverter.infer_dims",
    "ارفيز_أساس_يو_نومبيرو_ينفير_ديمس": "arviz_base.io_numpyro.infer_dims",
    "ارفيز_أساس_يو_يمسي_فروم_يمسي": "arviz_base.io_emcee.from_emcee",
    "ارفيز_أساس_يو_يمسي_يمسي_كونفيرتير": "arviz_base.io_emcee.EmceeConverter",
    "ارفيز_أساس_يو_يمسي_يمسي_كونفيرتير_إلى_داتاتري": "arviz_base.io_emcee.EmceeConverter.to_datatree",
    "ارفيز_أساس_يو_يمسي_يمسي_كونفيرتير_ارجس_إلى_كساري": "arviz_base.io_emcee.EmceeConverter.args_to_xarray",
    "ارفيز_أساس_يو_يمسي_يمسي_كونفيرتير_بلوبس_إلى_قاموس": "arviz_base.io_emcee.EmceeConverter.blobs_to_dict",
    "ارفيز_أساس_يو_يمسي_يمسي_كونفيرتير_بوستيريور_إلى_كساري": "arviz_base.io_emcee.EmceeConverter.posterior_to_xarray",
}

ARVIZ_BASE_CONSTS = {
    "ارفيز_أساس_أساس_TYPE_تشيكينج": "arviz_base.base.TYPE_CHECKING",
    "ارفيز_أساس_أنواع_TYPE_تشيكينج": "arviz_base.types.TYPE_CHECKING",
}

IMPORT_MODULES = ['arviz_base', 'arviz_base.base', 'arviz_base.citations', 'arviz_base.converters', 'arviz_base.datasets', 'arviz_base.io_cmdstanpy', 'arviz_base.io_dict', 'arviz_base.io_emcee', 'arviz_base.io_numpyro', 'arviz_base.io_pystan', 'arviz_base.labels', 'arviz_base.rcparams', 'arviz_base.reorg', 'arviz_base.sel_utils', 'arviz_base.transform', 'arviz_base.types', 'arviz_base.utils']
IMPORT_CHECK = r"(?<![\w.])(?:arviz_base)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARVIZ_BASE_HELP = [
    "# arviz_base - مكتبة arviz_base للغة APL",
]

_ARVIZ_BASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _arviz_base_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARVIZ_BASE_CONSTS:
        return ARVIZ_BASE_CONSTS[word]
    if word in ARVIZ_BASE_FUNCS:
        return ARVIZ_BASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARVIZ_BASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARVIZ_BASE_TOKEN.sub(_arviz_base_replace, text)
