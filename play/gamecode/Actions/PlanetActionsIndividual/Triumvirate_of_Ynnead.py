from ...Phases import DeployPhase

async def triumvirate_of_ynnead(self, name, game_update_string, primary_player, secondary_player, chosen_planet):
    if self.action_object.chosen_first_card:
        if self.trium_tracker[1] != chosen_planet:
            await DeployPhase.deploy_card_routine(self, name, chosen_planet, discounts=1)
        else:
            await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                              "Triumvirate of Ynnead must deploy the units to different planets.")
