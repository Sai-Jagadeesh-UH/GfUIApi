from nicegui import ui
import polars as pl


from handleCache import meta, pipes, meters

metersDf = meters()

ui.label("Hello Guys!")

AllOptions = {
    'PipeName': list(metersDf['PipeName'].unique()),
    'FacilityType': list(metersDf['FacilityType'].unique()),
    'State': list(metersDf['State'].unique()),
    'County': list(metersDf['County'].unique())
}


with ui.row().classes('flex w-full'):

    available_options = dict(
        **AllOptions
    )
    selected_options = dict()

    @ui.refreshable
    def location_cards():
        if selected_options.get('PipeName', None):
            for pipe in selected_options['PipeName']:
                with ui.card().classes('flex-1 w-full justify-center items-center'):
                    internal_options = {
                        "FacilityType" :  list(metersDf.filter(pl.col('PipeName')==pipe)['FacilityType'].unique()),
                        "State" : list(metersDf.filter(pl.col('PipeName')==pipe)['State'].unique()),
                        "County": list(metersDf.filter(pl.col('PipeName')==pipe)['County'].unique()),
                    }



                    def update_on_facilityType():
                        
                        if(internal_options['FacilityType']):
                            internal_options['State'] = list(metersDf.filter(pl.col('PipeName')==pipe)['State'].unique())
                        else:
                            internal_options['State'] = list(metersDf.\
                                                             filter(pl.col('PipeName')==pipe and pl.col('FacilityType').is_in(internal_options['FacilityType']))\
                                                                .select('State').unique())
                        State_selection.set_options(internal_options['State'])
                        State_selection.set_value(None)
                        # State_selection.s


                    ui.html(f"<h6> Pipeline : {pipe}</h6>")

                    ui.select(label="FacilityType ",
                            options=internal_options['FacilityType'],
                            # value='All',
                            clearable=True,
                            multiple=True)\
                                .classes('flex-1 w-full')\
                                .bind_value(internal_options,"FacilityType")\
                                .on_value_change(update_on_facilityType)
                    
                    State_selection = ui.select(label="State ",
                            options=internal_options['State'],
                            # value='All',
                            clearable=True,
                            multiple=True)\
                                .classes('flex-1 w-full')\
                                .bind_value(internal_options,"State")
                                # .on_value_change(update_on_facilityType)

    with ui.card().classes('w-full bg-grey-700 '):
        with ui.row().classes('flex w-full p-2'):
            ui.select(label="Select Pipeline",
                    options=available_options['PipeName'],
                    value=None,
                    with_input=True,
                    new_value_mode='add',
                    multiple=True,
                    clearable=True,
                    on_change=lambda: location_cards.refresh()
                        )\
                .bind_value(selected_options,'PipeName')\
                .classes('flex-1')
            
            ui.label().bind_text_from(selected_options,'PipeName',lambda x: " ".join(x)).classes('flex-1')

with ui.card().classes('hidden flex w-full ').bind_visibility(selected_options, 'PipeName'):
    with ui.row().classes('flex w-full justify-center items-center'):
        location_cards()    

if __name__ in {"__main__", "__mp_main__"}:
    ui.run()
