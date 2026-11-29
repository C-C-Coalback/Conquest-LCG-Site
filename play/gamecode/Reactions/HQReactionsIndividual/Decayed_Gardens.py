async def decayed_gardens(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if player_owning_card.get_lumbering_given_pos(planet_pos, unit_pos):
        player_owning_card.increase_attack_of_unit_at_pos(planet_pos, unit_pos, 3, expiration="NEXT")
        self.delete_reaction()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target", current_reaction + " can only target Lumbering units.")
