async def obedience(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if game_update_string[1] == primary_player.number:
        if primary_player.headquarters[unit_pos].get_is_unit():
            if primary_player.get_faction_given_pos(-2, unit_pos) != "Necrons":
                reaction.chosen_first_card = True
                reaction.misc_target_unit = (-2, unit_pos)
                primary_player.set_aiming_reticle_in_play(-2, unit_pos, "blue")
            else:
                await self.send_mistarget_message(primary_player.name_player, "Invalid Target",
                                                  current_reaction + " can only target non-Necron units.")
