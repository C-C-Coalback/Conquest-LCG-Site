from ...Phases import DeployPhase

async def ambush(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if not self.omega_ambush_active or self.infested_planets[planet_pos]:
        if self.card_type_of_selected_card_in_hand == "Attachment":
            await DeployPhase.deploy_card_routine_attachment(self, name, game_update_string, True)
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                          "Subject Omega can only ambush cards at infested planets.")
