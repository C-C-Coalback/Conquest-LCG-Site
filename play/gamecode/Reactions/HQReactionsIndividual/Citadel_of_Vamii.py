async def citadel_of_vamii(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, reaction, current_reaction):
    if player_owning_card.get_card_type_given_pos(planet_pos, unit_pos) == "Support":
        if player_owning_card.headquarters[unit_pos].get_damage() > 0:
            player_owning_card.headquarters[unit_pos].decrease_damage(1)
            self.delete_reaction()
    else:
        await self.send_mistarget_message(primary_player.name_player, "Invalid Target", current_reaction + " can only target supports.")
